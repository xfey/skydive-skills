---
name: rhino-vector-export
title: "DWG and DXF schemes, AI scale and SVG output"
description: "Transfer planar CAD curves or scaled graphics without applying sheet scale twice."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Make2D", "Export", "DWG", "DXF", "AI", "SVG", "Scale"]
sources:
  - title: "McNeel · Rhino 8 · AutoCAD (.dwg, .dxf) import/export"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/fileio/autocad_dwg_dxf_import_export.htm"
  - title: "McNeel · Rhino 8 · Adobe Illustrator (.ai) Import/Export"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/fileio/ai_ai_import_export.htm"
  - title: "McNeel · Rhino 8 · Scalable Vector Graphics (.svg) import/export"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/fileio/scalable%20vector%20graphics_svg_import_export.htm"
  - title: "McNeel · Rhino 8 · Export"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/export.htm"
  - title: "McNeel · Rhino 8 · Make2D"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/make2d.htm"
---

# DWG and DXF schemes, AI scale and SVG output

Use **Make 2-D Drawing** (`_Make2D`) for projected edge curves, then **File → Export Selected** (`_Export`). For existing planar outlines select the curves directly.

- For **DWG/DXF** choose the destination version and **Export Scheme**. **Natural** preserves supported curve types. **Polylines** samples curves into segments. Use **Lines** for separate segments or **Solids** for compatible solid transfer.

- For **AI** use a parallel viewport and **Preserve model scale** to specify the model and paper units. Perspective only allows a view snapshot. Choose RGB or CMYK and whether hatches become solid fills.

![DWG and DXF schemes, AI scale and SVG output · DWG / DXF / AI · 1∶20 / SVG · Layout](./assets/controls.svg)

- For **SVG**, choose **Vector output** and **View and Output Scale**. Pick a viewport window or a layout with its page size. Set output color to print, display or black and white.

- A 1000 mm curve at 1∶20 should measure 50 mm on paper. If a layout detail already applies 1∶20, export the sheet at 1∶1.
