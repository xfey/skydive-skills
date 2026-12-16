---
name: figma-pattern-source
title: "Pattern fills and shared source layers"
description: "Reference one source from multiple fills or strokes while controlling tiling and scale per layer."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [pattern fill, tile, source, Figma Draw]
sources:
  - title: "Use patterns as a fill or stroke"
    url: "https://help.figma.com/hc/en-us/articles/31616030150167-Use-patterns-as-a-fill-or-stroke"
  - title: "Create a strawberry illustration using pattern fills, vector networks, and effects"
    url: "https://help.figma.com/hc/en-us/articles/33025308147223-Create-a-strawberry-illustration-using-pattern-fills-vector-networks-and-effects"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Pattern fills and shared source layers

A pattern source can be a layer, group or frame in the same file. Editing that source updates linked patterns.

- For a multi-layer source, select the layers and use **Cmd+G** (Windows **Ctrl+G**). Keep the source separate from the destination. Use Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Rename selection** to give the source a searchable layer name.

- On the destination click the **Fill** or **Stroke** swatch. Choose **Pattern → Select source** and click the source object on the canvas.

- **Tile type** defines the repeat arrangement. Use **Direction** where available and **Alignment** to position the repeat within the layer.

![A shared source feeds two tile densities](./assets/pattern-source.svg)

- **Scale** changes the repeat size. **X spacing** and **Y spacing** adjust the gaps independently. Change only one axis for unequal row and column spacing.

- Duplicate the destination with **Cmd+D** (Windows **Ctrl+D**). Change its scale or opacity to override local rendering. Edit the source to change the repeated artwork everywhere.
