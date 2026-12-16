---
name: davinci-resolve-project-archive-dra
title: "Project Archive media options and .dra restoration"
description: "Choose original or proxy media for a portable archive and restore a project that references the archive folder."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Project Manager", ".dra", ".drp", "Proxy Media"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 94–95, 215"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=94"
---

# Project Archive media options and .dra restoration

Export Project writes a **.drp** project file with external media references. Export Project Archive creates a **.dra directory** with selected media and project data.

1. Open Project Manager with the Home icon. Right-click the project → `Export Project Archive`. Choose the destination volume and archive name.

2. Include `Media Files` for camera originals. `Proxy Media` adds linked proxies. `Render Cache` increases archive size and can be omitted when effects can be rebuilt.

3. For a lightweight edit select only Proxy Media. If a clip lacks a proxy, Resolve includes its original. Review missing-media errors before moving the folder.

![The restored project uses media inside the transferred archive directory](./assets/diagram.svg)

4. Move the **entire** .dra folder to its working location. In the destination Project Manager right-click empty space → `Restore Project Archive` and select that directory.

5. Restore registers the project in the library while media stays in the archive directory. For proxy-only transfers relink camera originals before full-resolution finishing.
