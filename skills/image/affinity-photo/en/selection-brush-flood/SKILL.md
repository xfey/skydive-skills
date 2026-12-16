---
name: affinity-photo-selection-brush-flood
title: "Selection Brush and Flood Select boundaries"
description: "Control edge snapping, color tolerance and connectivity when building pixel selections."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Flood Select", "Tolerance", "Selection Brush", "Contiguous", "Contiguous off"]
sources:
  - title: "Affinity Photo 2 · Selection Brush Tool"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Tools/tools_selectionBrush.html"
  - title: "Affinity Photo 2 · Flood Select Tool"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Tools/tools_floodSelect.html"
  - title: "Affinity Photo 2 · Keyboard shortcuts"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Selection Brush and Flood Select boundaries

Control edge snapping, color tolerance and connectivity when building pixel selections.

1. Press **W** to cycle to **Selection Brush Tool**. In **Add**, paint within the region. **Snap to edges** lets the selection grow to contrast boundaries. Narrow **Width** with **[** near small gaps.

2. Use **Subtract** to push the edge back. **All layers** samples the composite. **Soft edges** smooths the boundary before further refinement.

![Selection Brush and Flood Select boundaries · Selection Brush · Contiguous · Contiguous off](./assets/controls.svg)

3. Switch to **Flood Select Tool** and set **Source**. Drag from a sample to adjust **Tolerance**. Higher values accept more color variation. Disable **Contiguous** to include isolated matches.

4. With Flood Select, **⇧-drag** (**Shift+drag**) adds and **⌥-drag** (**Alt+drag**) subtracts. **Intersect** retains only the overlap. **⌘D** (**Ctrl+D**) clears the selection.
