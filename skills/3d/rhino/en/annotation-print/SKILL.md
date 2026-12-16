---
name: rhino-annotation-print
title: "Annotation scales, dimensions and print weights"
description: "Keep text size consistent across detail scales and preview plotted linework."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["DocumentProperties", "Dim", "DimAligned", "PrintDisplay", "Print", "Annotation Styles", "Print Width", "Scale"]
sources:
  - title: "McNeel · Rhino 8 · Annotation properties"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/documentproperties/annotation.htm"
  - title: "McNeel · Rhino 8 · Dim"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/dimension_commands.htm"
  - title: "McNeel · Rhino 8 · PrintDisplay"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/printdisplay.htm"
  - title: "McNeel · Rhino 8 · Print"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/print.htm"
---

# Annotation scales, dimensions and print weights

Open **File → Properties → Annotation Styles** (`_DocumentProperties`). Set a current style with paper text height, arrow size, units and precision.

- **Enable model space scaling** multiplies component sizes in model views. Height 2.5 × model space scale 50 displays as 125 model units with matching units.

- **Enable layout space scaling** holds text and arrows at a constant sheet size across detail scales. Revisit this after opening DWG or DXF, which disables it.

![Annotation scales, dimensions and print weights · Model / Layout / PrintDisplay](./assets/controls.svg)

- Use **Linear Dimension** (`_Dim`) for horizontal or vertical measures and **Aligned Dimension** (`_DimAligned`) for the picked direction. **Continue** shares the last endpoint and **Baseline** shares the origin.

- **Print Preview** (`_PrintDisplay`) switches between display and print colors with plotted widths. Open **Print** (`_Print`, ⌘+P, Windows Ctrl+P), choose layout and 1∶1 output. Use vector output for linework or raster for shaded imagery.
