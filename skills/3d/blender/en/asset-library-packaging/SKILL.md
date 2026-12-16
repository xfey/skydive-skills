---
name: blender-asset-library-packaging
title: "Asset Browser catalogs, packed resources and import methods"
description: "Map catalog IDs to paths and choose how linked, appended and reused data respond to source edits."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Asset Browser", "catalogs", "Pack Resources", "Link", "Append"]
sources:
  - title: "Blender 4.5 · Asset Browser"
    url: "https://docs.blender.org/manual/en/4.5/editors/asset_browser.html"
  - title: "Blender 4.5 · Asset Catalogs"
    url: "https://docs.blender.org/manual/en/4.5/files/asset_libraries/catalogs.html"
  - title: "Blender 4.5 · Packed Data"
    url: "https://docs.blender.org/manual/en/4.5/files/blend/packed_data.html"
  - title: "Blender 4.5 · File Paths"
    url: "https://docs.blender.org/manual/en/4.5/editors/preferences/file_paths.html"
---

# Asset Browser catalogs, packed resources and import methods

Library roots tell Blender where to scan. Catalogs group assets across files, independently of disk folders.

- In `Edit → Preferences → File Paths → Asset Libraries` click **+** and register a directory containing source blend-files.

- In the Outliner right-click the finished object or collection and choose **Mark as Asset**. Open **Asset Browser → Current File** and select the new thumbnail.

- In the catalog tree **+** adds a catalog under the selection. Drag thumbnails into it. Use **N** for tags and descriptions.

![Library root · Library · Source.blend · blender_assets.cats.txt · Catalog / Child](./assets/setup-tree.svg)

- Use `File → External Data → Pack Resources` and save the blend-file. This embeds eligible textures. Keep non-packable media such as movie clips alongside the library with relative paths.

- Save catalog changes. Copy **blender_assets.cats.txt** with the library root. It maps the catalog IDs stored on assets to readable paths.

- In the destination browser header choose **Link** for source updates on reload, **Append** for local copies or **Append (Reuse Data)** to share previously imported dependencies.

![Import behavior · Shared updates · Independent · Reuse dependencies](./assets/result-net.svg)
