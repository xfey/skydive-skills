---
name: final-cut-pro-roles-stems
title: "Role stems and multitrack QuickTime export"
description: "Map dialogue, music and effects to files or tracks with discrete channel layouts."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Roles as", "stems", "multitrack QuickTime"]
sources:
  - title: "Apple · Share roles as files"
    url: "https://support.apple.com/guide/final-cut-pro/share-roles-as-files-verc9c84cdbc/mac"
  - title: "Apple · Export roles"
    url: "https://support.apple.com/guide/final-cut-pro/export-roles-verb71cb7e5/mac"
  - title: "Apple · View and reassign roles"
    url: "https://support.apple.com/guide/final-cut-pro/view-and-reassign-roles-verb71cbb80/mac"
---

# Role stems and multitrack QuickTime export

Each export row represents an output. Multiple roles on one row are mixed together.

1. Inspect component assignments under `Audio inspector > Audio Configuration` and enable the intended roles in `Index > Roles`. Check subroles before combining microphones.

2. Choose `File > Share > Export File`. Under Settings choose a mastering format. In `Roles > Roles as` choose `Audio Only as Separate Files` for stems or `Multitrack QuickTime Movie` for one container.

![Two delivery rows from three roles · Dialogue / Music / Effects / Dialogue stem / Music + Effects](./assets/diagram.svg)

3. Use Add File or Add Track for each independent output. Use Add Role inside a row to combine subroles. Remove any unintended full mix row.

4. Set Channels per row to Mono, Stereo or Surround. For a separate dialogue stem and a music-and-effects mix, keep Dialogue alone and share a second row between Music and Effects.

5. Use `Roles as > Save As` to store the mapping as a preset before clicking Next.
