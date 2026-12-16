---
name: affinity-designer-shape-builder
title: "Shape Builder regions and cleanup"
description: "Combine, delete or copy selected regions and control leftover geometry."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Add", "Delete", "Create", "Shape Builder Tool", "Clean up"]
sources:
  - title: "Affinity Designer 2 · Shape Builder Tool"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Tools/tools_shapeBuilder.html"
  - title: "Affinity Designer 2 · Adding objects by shape building"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ObjectControl/join_shapeBuilder.html"
  - title: "Affinity Designer 2 · Keyboard shortcuts"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Shape Builder regions and cleanup

Combine, delete or copy selected regions and control leftover geometry.

1. Preselect intersecting paths and choose **Shape Builder Tool (S)**. With no **Action** selected, use **Drag method** to mark regions by freehand stroke, straight line or marquee. Hatching marks candidates.

2. **Add** replaces affected geometry with the combined shape. **Delete** removes marked areas. **Create** makes a new shape while retaining originals. The numeric keypad shortcuts are `+`, `-` and `*` respectively.

![Shape Builder regions and cleanup · Add · Delete · Create](./assets/controls.svg)

3. Choose an action first to apply it as each drag ends. Hold **⌥** (**Alt**) while dragging to delete. **Use style from first selected area** inherits the starting region’s fill, stroke and effects.

4. Under **Clean up**, **Internal curves** trims intrusions and **Connected curves** clears crossing open paths. **All unused geometry** also discards unused outside shapes. Choose **None** to keep remnants.
