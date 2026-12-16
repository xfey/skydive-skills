---
name: indesign-layout-grids
title: "Layout grids and frame grid capacity"
description: "Plan CJK line and character counts and control alignment inside individual frame grids."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Layout Grid", "Frame Grid", "Grid Align", "Char Aki"]
sources:
  - title: "Create and customize layout grids"
    url: "https://helpx.adobe.com/indesign/desktop/layout-and-grid-tools/grids/create-customize-layout-grids.html"
  - title: "Set frame grid properties"
    url: "https://helpx.adobe.com/indesign/desktop/layout-and-grid-tools/grids/set-frame-grid-properties.html"
  - title: "Convert between text frames and frame grids"
    url: "https://helpx.adobe.com/indesign/desktop/layout-and-grid-tools/grids/convert-text-frames-grids.html"
---

# Layout grids and frame grid capacity

A layout grid describes the page. A frame grid holds text and gives its characters a local cell structure in East Asian editions.

1. **Page.** In `File > New > Document` choose **Layout Grid**, or use `Layout > Layout Grid`. Set horizontal or vertical direction, font size, characters per line, lines and columns. The starting point determines which margins absorb remaining space.

2. **Pitch.** Char Aki adds space between cells. Line Aki separates lines. For square 10 pt cells with 2 pt line spacing the line pitch is 12 pt.

![Layout grid · Columns and gutter · Frame grid · Local character and line counts](./assets/layout-grids.svg)

3. **Frame.** Use the Horizontal or Vertical Grid tool, then `Object > Frame Grid Options`. A single column of 20 cells × 30 lines holds 600 full cells before indents, punctuation rules and partial lines.

4. **Alignment.** Set Grid Align for the line’s reference within the grid and Char Align for different character sizes within the line. **Char Count** displays the frame capacity when adjusting its edges.
