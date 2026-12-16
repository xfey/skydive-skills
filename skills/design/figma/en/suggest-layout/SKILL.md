---
name: figma-suggest-layout
title: "Suggest auto layout and nested frame correction"
description: "Infer layout groups from freeform layers and correct flow, nesting and sizing at each level."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Suggest auto layout, flow, freeform, nested frames]
sources:
  - title: "Toggle on auto layout in designs"
    url: "https://help.figma.com/hc/en-us/articles/5731482952599-Toggle-on-auto-layout-in-designs"
  - title: "Use the horizontal and vertical flows in auto layout"
    url: "https://help.figma.com/hc/en-us/articles/31289464393751-Use-the-horizontal-and-vertical-flows-in-auto-layout"
  - title: "Guide to auto layout in Figma"
    url: "https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma"
  - title: "Baseline #25 – Using Auto Layout in Figma"
    url: "https://newsletter.baselinedesign.com/baseline-25-using-auto-layout-in-figma/"
---

# Suggest auto layout and nested frame correction

**Suggest auto layout** can create several nested frames in one operation. Process complex layouts one region at a time.

- Select layers that should remain together and apply **Shift+A** before running inference. Set their flow and gap explicitly.

- Select the containing frame. Press **Control+Shift+A** (Windows **Ctrl+Alt+Shift+A**), search Quick Actions **Cmd+K** (Windows **Ctrl+K**) for **Suggest auto layout** or right-click **More layout options → Suggest auto layout**.

- Expand **Layers** and move misplaced children to the correct parent. Change **Flow** if a horizontal group was inferred as vertical or vice versa.

![A flexible child absorbs a width change while the nested group retains its internal gap](./assets/suggest-layout.svg)

- For a wrongly inferred wrapper, select just that frame and press **Option+Shift+A** (Windows **Alt+Shift+A**) to remove its layout. Reapply the correct flow to the intended layers.

- Use **Fill container** for flexible children and **Hug contents** for groups sized by their contents. Resize with **V** to isolate any unintended fixed dimensions.
