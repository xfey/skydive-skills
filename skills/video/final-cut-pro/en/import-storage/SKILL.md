---
name: final-cut-pro-import-storage
title: "Import storage, folder keywords and camera archives"
description: "Preserve camera card structure or link organized files while importing their metadata."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Media Import", "Leave files in place", "camera archive"]
sources:
  - title: "Apple · Organize files during import"
    url: "https://support.apple.com/guide/final-cut-pro/organize-files-during-import-ver392f50c2/mac"
  - title: "Apple · Import from your Mac or storage device"
    url: "https://support.apple.com/guide/final-cut-pro/import-from-your-mac-or-storage-device-ver418155a4/mac"
  - title: "Apple · Create camera archives"
    url: "https://support.apple.com/guide/final-cut-pro/create-camera-archives-ver64e710fd/mac"
  - title: "Apple · Import from an archive or disk image"
    url: "https://support.apple.com/guide/final-cut-pro/import-from-an-archive-or-disk-image-ver41816dc2/mac"
---

# Import storage, folder keywords and camera archives

The destination event organizes browser clips. The library’s media storage setting determines where copied files live.

1. Open `File > Import > Media` (**⌘I**). Select a disk folder, choose an existing event or create one, then inspect Files on the right.

2. `Copy to library` creates a copy at the configured storage location. `Leave files in place` links existing disk files. A library copy alone carries only those links.

![Storage and media references · Source / Copy to library / Stored copy / Leave files in place / Linked file](./assets/diagram.svg)

3. In Keywords enable `From folders` or `From Finder tags`. Import Selected creates Keyword Collections from the corresponding names without changing the folder tree.

4. For a mounted camera source select the camera in Media Import and click `Create Archive` at lower left. Name it and set Destination to preserve the card structure.

5. To import selected shots later use **⌘I**, browse to the archive under Devices and double-click it to open its clip list.
