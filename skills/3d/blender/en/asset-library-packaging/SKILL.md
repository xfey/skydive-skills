---
name: blender-asset-library-packaging
title: "Package a portable Asset Browser library"
description: "Bundle textures, assign asset catalogs and choose how linked or appended instances reuse data."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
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

# Package a portable Asset Browser library

Keep the library root, catalog file and source blend-files together. Catalogs organize assets independently of the folder tree.

1. Create a folder such as **StudioKit**. Add it under `Edit → Preferences → File Paths → Asset Libraries` with **+**. Store a source file such as **Props.blend** inside it.
2. In the Outliner right-click the finished object or collection and choose **Mark as Asset**. Open **Asset Browser → Current File** and select the new thumbnail.
3. Use **+** in the catalog tree to create **Props**, then a child **Ceramics**. Drag the thumbnail there. In the **N** sidebar add a description and search tags.

![Library root · StudioKit · Props.blend · blender_assets.cats.txt · Props / Ceramics](./assets/setup-tree.svg)

4. Use `File → External Data → Pack Resources` and save the blend-file. This embeds eligible textures. Keep non-packable media such as movie clips alongside the library with relative paths.
5. Save catalog changes and include **blender_assets.cats.txt** from the root when copying StudioKit. It maps catalog identifiers to paths, so copying only Props.blend loses the library hierarchy.
6. In another file select StudioKit in the browser header. Use **Link** for upstream edits, **Append** for independent copies, or **Append (Reuse Data)** to reuse previously imported dependencies.

![Import behavior · Shared updates · Independent · Reuse dependencies](./assets/result-net.svg)
