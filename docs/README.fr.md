# Blender Rich Presence

[Español](../README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [한국어](README.ko.md) · [简体中文](README.zh-CN.md)

Extension communautaire non officielle pour **Blender 4.2 LTS – 5.3** qui affiche en temps réel sur votre profil Discord le projet et l'action en cours dans Blender, avec un bouton **Install Me** pour permettre à d'autres personnes de l'installer facilement.

> **Avis de marque :** Il s'agit d'une extension tierce développée par la communauté et **non** d'un produit officiel de la Blender Foundation. Le nom et le logo Blender appartiennent à [blender.org](https://www.blender.org).

## Ce qui est affiché sur Discord

- **Projet en cours :** nom du fichier `.blend`, `"Unsaved project"` (ou `"Proyecto sin guardar"` en espagnol) s'il n'est pas encore enregistré, ou `"Private project"` si le mode privé est activé.
- **Logo et version de Blender :** grande image (`blender_logo`) avec la version exacte (`bpy.app.version_string`).
- **Workspace actif :** Layout, Modeling, Sculpting, UV Editing, Shading, Animation, Rendering, Compositing, Geometry Nodes, Scripting ou vos workspaces personnalisés.
- **Action en temps réel :**
  - Rendu en cours (`Rendering (Frame X / Y)`).
  - Lecture d'animation (`Playing animation`).
  - État inactif après quelques minutes sans activité (`Idle`).
  - Mode actuel (Object, Edit, Sculpt, Weight Paint, Texture Paint, Pose, etc.) et dernière opération pertinente (extrusion, déplacement, rotation, sculpture, biseau, etc.).
- **Temps écoulé** de la session.
- **Bouton `"Install Me"` :** redirige vers la page d'installation (`https://maudevvr.github.io/blender-rich-presence/` par défaut).

## Compatibilité

- **Blender :** `4.2 LTS` à `5.3` (format officiel Extension avec `blender_manifest.toml`).
- **Systèmes d'exploitation :** Windows, macOS et Linux.
- **Dépendances :** inclut le wheel Python pur `pypresence-4.6.2-py3-none-any.whl` directement dans l'extension (compatible avec Python 3.11 de Blender 4.2–5.0 et Python 3.13 de Blender 5.1–5.3). L'utilisateur final n'a **pas** besoin d'utiliser `pip`.

---

## Installation

Vous disposez de trois méthodes d'installation depuis la page officielle de l'extension : **https://maudevvr.github.io/blender-rich-presence/**

1. **Glisser-déposer (plus rapide) :** faites glisser le bouton d'installation depuis la page web directement sur la fenêtre ouverte de Blender et confirmez lorsque Blender vous le demande.
2. **Dépôt distant (mises à jour automatiques) :**
   - Dans Blender, allez dans `Edit > Preferences > Get Extensions`.
   - Cliquez sur le menu **Repositories** (`+`) > **Add Remote Repository**.
   - Collez l'URL : `https://maudevvr.github.io/blender-rich-presence/repo/index.json`
   - Recherchez **Blender Rich Presence** et installez-la.
3. **Téléchargement manuel :** téléchargez l'archive `.zip` depuis la page web ou [GitHub Releases](https://github.com/MauDevVR/blender-rich-presence/releases), puis dans Blender allez dans `Edit > Preferences > Get Extensions > ⌄ > Install from Disk...`.

---

## Configuration du Discord Developer Portal (optionnel pour les forks)

L'extension **est déjà préconfigurée** avec son Application ID intégré : elle fonctionne immédiatement après l'installation dès que l'accès en ligne est activé dans Blender.

Si vous créez votre propre fork et souhaitez utiliser une autre application Discord ou personnaliser les ressources :

1. Connectez-vous au [Discord Developer Portal](https://discord.com/developers/applications).
2. Cliquez sur **New Application**, donnez-lui un nom (par exemple `Blender`) et acceptez les conditions.
3. Dans l'onglet **General Information**, copiez l'**Application ID**.
4. Téléchargez le logo officiel de Blender depuis [blender.org/about/logo](https://www.blender.org/about/logo/) (respectez toujours les directives de marque : utilisez le logo officiel sans modifier ni les couleurs, ni la forme, ni les proportions).
5. Dans le portail Discord, ouvrez **Rich Presence > Art Assets** et cliquez sur **Add Image(s)** :
   - Importez le logo de Blender (minimum `512x512` px).
   - Nommez-le exactement : **`blender_logo`** (en minuscules).
   - Enregistrez les modifications. *(Discord peut mettre quelques minutes à propager l'image).*
6. Mettez à jour `DEFAULT_DISCORD_APP_ID` dans `extension/state.py` avec votre **Application ID** et reconstruisez le paquet avec `python scripts/build.py`.

Dans Blender, assurez-vous également que **Allow Online Access** est activé dans `Edit > Preferences > System > Network` si vous avez bloqué l'accès en ligne globalement.

> **Remarque sur le bouton "Install Me" :** Discord masque ou désactive généralement le clic sur les boutons lorsque vous consultez votre *propre* profil. Demandez à un ami ou vérifiez depuis un autre compte pour voir le bouton fonctionner normalement.

---

## Préférences disponibles

Dans `Edit > Preferences > Add-ons > Blender Rich Presence`, vous pouvez configurer :

- Activer ou désactiver la présence à tout moment.
- **Mode privé :** masque le nom du fichier `.blend`.
- Choisir les champs affichés (projet, version, workspace, action/mode, dernière opération, temps écoulé et bouton `"Install Me"`).
- Langue des textes sur Discord et dans les préférences (**Español** / **English**).
- **URL** personnalisée (`https://...`) du bouton `"Install Me"`.

---

## Développement local et empaquetage

```powershell
# 1. Créer un environnement virtuel avec la même version de Python que votre Blender (3.13 pour 5.1-5.3, 3.11 pour 4.2-5.0)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Installer les dépendances de développement (dans le venv uniquement)
pip install -r requirements-dev.txt

# 3. Exécuter les tests unitaires (sans dépendance à bpy) et le linter
pytest -v
ruff check extension scripts tests

# 4. Valider, empaqueter (.zip) et générer index.json avec Blender
python scripts/build.py
```

Les fichiers générés sont placés dans `dist/repo/` (`blender_rich_presence-<version>.zip` et `index.json`) ainsi que `dist/index.html`.

## Licence

Distribuée sous licence **GPL-3.0-or-later**. Consultez [LICENSE](../LICENSE) pour plus de détails.
