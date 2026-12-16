---
name: sketchup-layout-export
title: "LayOut PDF and DWG sheet export"
description: "Control page ranges, image quality, CAD layer mapping and model-space output."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["LayOut", "PDF", "DWG", "DXF", "Model Space"]
sources:
  - title: "SketchUp · Create a PDF"
    url: "https://help.sketchup.com/en/create-pdf"
  - title: "LayOut · Exporting CAD Data from LayOut"
    url: "https://help.sketchup.com/en/layout/exporting-cad-data-layout"
  - title: "LayOut · Document Setup"
    url: "https://help.sketchup.com/en/layout/document-setup"
---

# LayOut PDF and DWG sheet export

In LayOut open **Window → Document Setup → Paper** to set sheet dimensions. Under **Rendering**, set output resolution and check whether **Output Override** converts raster viewports during export.

- **File → Export → PDF** writes a single multipage file. On macOS open **Options** in the export dialog (Windows choose a filename and click **Save**). Choose all pages or a range.

- **Compress Images** balances file size and raster detail. Enable **Create PDF Layers from LayOut Layers** for switchable sheet layers. Print at actual size to maintain viewport scales.

![PDF  ·  one multipage file · CAD  ·  separate files](./assets/controls.svg)

- For CAD use **File → Export → DWG/DXF**. Set page range and AutoCAD version. Clear **Export Each Page as a Separate File** to combine sheets in one file.

- Check layer inclusion, **Color by Layer** and **Ignore Fills**. Clear Ignore Fills to include fills. Stacked SketchUp viewports can yield overlapping linework in the CAD file.

- **Export All to Model Space** places entities at current paper size. A 1:50 viewport stays sheet-sized. For real-size 3D geometry, export the SKP through SketchUp’s **File → Export → 3D Model**.
