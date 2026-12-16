---
name: figma-shape-builder
title: "Shape builder region extraction, subtraction and merging"
description: "Operate directly on intersection regions with click, modifier-click and drag gestures."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Shape builder, extract region, vector editing]
sources:
  - title: "Create custom shapes with the shape builder tool"
    url: "https://help.figma.com/hc/en-us/articles/31616004109847-Create-custom-shapes-with-the-shape-builder-tool"
  - title: "Edit vector layers"
    url: "https://help.figma.com/hc/en-us/articles/360039957634-Edit-vector-layers"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Shape builder region extraction, subtraction and merging

**Shape builder** changes the source geometry directly. Keep a source copy with **Cmd+D** (Windows **Ctrl+D**) if the original contours must remain editable.

- For a stroke whose visible thickness should bound a region, first run Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Outline stroke**. Select overlapping vectors, press **Enter** for vector edit mode and choose **Shape builder** in the secondary toolbar.

- Hover to preview the region bounded by intersections. Include all layers that should contribute boundaries in the initial selection.

- **Extract** — Click a region once to separate it onto its own layer. Exit vector edit mode to reposition the extracted layer.

![Click extracts the lens, modifier-click cuts and dragging merges](./assets/shape-builder.svg)

- **Subtract** — Hold **Option** (Windows **Alt**) and click a highlighted region to remove just that region.

- **Merge** — Drag through adjacent regions in one gesture. Release to combine the traversed areas and remove their internal boundaries.
