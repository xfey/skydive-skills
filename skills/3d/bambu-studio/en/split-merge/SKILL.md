---
name: bambu-studio-split-merge
title: "Split shells and merge objects"
description: "Keep multipart registration for coloring or separate shells for independent placement."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Split to objects", "Split to parts", "Objects", "Cut", "Merge", "Merge into Single Part"]
sources:
  - title: "Bambu Lab Wiki · Split to Objects/Parts"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/split-to-objects-parts"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Split shells and merge objects

**Prepare → Split to objects** separates disconnected shells into independent rows. Each object drops to the bed and can move to another plate.

- **Split to parts** retains a single parent and the original offsets. Expand it under **Objects** to select individual regions for filament assignment.

- A connected solid has no shell boundary to split. Use **Cut** (**C** on all platforms) to introduce a new dividing plane.

![Split to objects / Split to parts](./assets/controls.svg)

- Select several objects, right-click → **Merge** to keep their current relative placement under one parent. This enables a child to sit above Z zero.

- Move the parent to preserve alignment. Select a child for local edits. **Merge into Single Part** removes that separate part selection.
