---
name: illustrator-compound-logo
title: "Shape Builder and Pathfinder: region edits and live compound shapes"
description: "Shape Builder merges or erases selected regions, while Pathfinder shape modes can preserve the original paths for later edits."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Shape Builder, Pathfinder, compound shape, Minus Front]
sources:
  - title: "Create shapes using the Shape Builder tool"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/reshape-transform-objects/create-shapes-using-the-shape-builder-tool.html"
  - title: "Create compound shapes with Pathfinder"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/reshape-transform-objects/create-compound-shapes-with-pathfinder.html"
  - title: "Pathfinder panel overview"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/reshape-transform-objects/pathfinder-panel-overview.html"
---

# Shape Builder and Pathfinder: region edits and live compound shapes

Use region edits to redraw boundaries directly. Use a compound shape when an overlap must follow its component paths.

1. **Merge.** Select intersecting paths, press **Shift+M** for **Shape Builder** and hover to preview a region. Drag across the internal edges to remove them and join adjacent regions.
2. **Erase.** Hold **Option** (Windows **Alt**) and click or drag over unwanted regions. These operations change the paths immediately.

![Shape Builder · merge regions · Two intersecting paths · Drag across both internal edges](./assets/setup.svg)

3. **Choose a mode.** In `Window > Pathfinder` (**Shift+Cmd+F9**, Windows **Shift+Ctrl+F9**), **Unite** combines outlines. For two shapes, **Intersect** keeps the overlap and **Exclude** removes it.
4. **Keep the cut editable.** Place the cutter above the base. Select both and **Option**-click (Windows **Alt**-click) **Minus Front** under **Shape Modes**. A plain click commits the subtraction.
5. **Edit components.** Use **Direct Selection (A)** or the **Layers** panel to move a component. In Pathfinder, **Release Compound Shape** restores the operands. **Expand** keeps only the resulting geometry.

![Pathfinder · live Minus Front · Subtract the front path · Reposition the same component](./assets/result.svg)
