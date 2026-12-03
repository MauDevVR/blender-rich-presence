"""Background Discord Rich Presence worker with rate-limiting and auto-reconnect."""

from __future__ import annotations

import asyncio
import logging
import queue
import threading
import time
from collections.abc import Callable
from typing import Any

log = logging.getLogger(__name__)

MIN_UPDATE_INTERVAL = 15.0
INITIAL_BACKOFF = 5.0
MAX_BACKOFF = 30.0
POLL_INTERVAL = 0.5


def _default_presence_factory(client_id: str) -> Any:
    from pypresence import Presence

    return Presence(client_id=client_id)


class DiscordRPCWorker:
    """Runs pypresence on a dedicated daemon thread fed by a thread-safe queue."""

    def __init__(
        self,
        presence_factory: Callable[[str], Any] | None = None,
        min_update_interval: float = MIN_UPDATE_INTERVAL,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        self._presence_factory = presence_factory or _default_presence_factory
        self._min_update_interval = min_update_interval
        self._clock = clock
        self._queue: queue.Queue[tuple[Any, ...]] = queue.Queue()
        self._thread: threading.Thread | None = None
        self._lock = threading.Lock()
        self._connected = False

    @property
    def is_connected(self) -> bool:
        with self._lock:
            return self._connected

    @property
    def is_running(self) -> bool:
        return self._thread is not None and self._thread.is_alive()

    def start(self) -> None:
        if self.is_running:
            return
        self._thread = threading.Thread(
            target=self._run,
            name="BlenderRichPresenceRPC",
            daemon=True,
        )
        self._thread.start()

    def enqueue_state(
        self,
        client_id: str,
        enabled: bool,
        payload: dict[str, Any] | None,
    ) -> None:
        """Queue the latest presence state without blocking the caller."""
        self._queue.put(("state", client_id.strip(), enabled, payload))

    def stop(self, timeout: float = 2.0) -> None:
        """Request worker shutdown, clear presence, and wait briefly."""
        thread = self._thread
        if thread is None:
            return
        self._queue.put(("stop",))
        if thread.is_alive():
            thread.join(timeout=timeout)
        self._thread = None
        with self._lock:
            self._connected = False

    def _set_connected(self, value: bool) -> None:
        with self._lock:
            self._connected = value

    def _drain_queue(self) -> tuple[bool, tuple[str, bool, dict[str, Any] | None] | None]:
        """Return (should_stop, latest_state_cmd) after draining queued items."""
        should_stop = False
        latest_state: tuple[str, bool, dict[str, Any] | None] | None = None

        try:
            first = self._queue.get(timeout=POLL_INTERVAL)
        except queue.Empty:
            return False, None

        items = [first]
        while True:
            try:
                items.append(self._queue.get_nowait())
            except queue.Empty:
                break

        for item in items:
            if item[0] == "stop":
                should_stop = True
            elif item[0] == "state":
                latest_state = (item[1], item[2], item[3])

        return should_stop, latest_state

    def _run(self) -> None:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)

        rpc: Any = None
        current_client_id = ""
        enabled = False
        pending_payload: dict[str, Any] | None = None
        last_sent_payload: dict[str, Any] | None = None
        last_sent_at = 0.0
        next_reconnect_at = 0.0
        backoff = INITIAL_BACKOFF
        logged_disconnect = False

        def disconnect(*, clear: bool) -> None:
            nonlocal rpc, last_sent_payload
            if rpc is not None:
                if clear:
                    try:
                        rpc.clear()
                    except Exception as exc:  # noqa: BLE001
                        log.debug("Ignoring Discord clear error: %s", exc)
                try:
                    rpc.close()
                except Exception as exc:  # noqa: BLE001
                    log.debug("Ignoring Discord close error: %s", exc)
                rpc = None
            if clear:
                last_sent_payload = None
            self._set_connected(False)

        try:
            while True:
                should_stop, latest_state = self._drain_queue()
                if should_stop:
                    break

                now = self._clock()

                if latest_state is not None:
                    new_client_id, new_enabled, new_payload = latest_state
                    if new_client_id != current_client_id:
                        disconnect(clear=True)
                        current_client_id = new_client_id
                        next_reconnect_at = 0.0
                        backoff = INITIAL_BACKOFF
                        logged_disconnect = False

                    enabled = new_enabled
                    if not enabled or not current_client_id or new_payload is None:
                        disconnect(clear=True)
                        pending_payload = None
                    else:
                        pending_payload = dict(new_payload)

                if not enabled or not current_client_id or pending_payload is None:
                    continue

                if rpc is None and now >= next_reconnect_at:
                    try:
                        candidate = self._presence_factory(current_client_id)
                        candidate.connect()
                        rpc = candidate
                        self._set_connected(True)
                        backoff = INITIAL_BACKOFF
                        logged_disconnect = False
                        last_sent_payload = None
                    except Exception as exc:  # noqa: BLE001
                        if not logged_disconnect:
                            log.debug("Discord RPC unavailable, retrying silently: %s", exc)
                            logged_disconnect = True
                        rpc = None
                        self._set_connected(False)
                        next_reconnect_at = now + backoff
                        backoff = min(backoff * 2.0, MAX_BACKOFF)
                        continue

                if rpc is not None and pending_payload != last_sent_payload:
                    elapsed = now - last_sent_at
                    if last_sent_at == 0.0 or elapsed >= self._min_update_interval:
                        try:
                            rpc.update(**pending_payload)
                            last_sent_payload = dict(pending_payload)
                            last_sent_at = now
                            pending_payload = None
                        except Exception as exc:  # noqa: BLE001
                            log.debug("Discord RPC update failed, will reconnect: %s", exc)
                            disconnect(clear=False)
                            next_reconnect_at = now + backoff
                            backoff = min(backoff * 2.0, MAX_BACKOFF)
        finally:
            disconnect(clear=True)
            loop.close()
