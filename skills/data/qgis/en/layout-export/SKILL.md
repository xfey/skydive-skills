---
name: qgis-layout-export
title: "Layout export to GeoPDF, SVG and high-resolution PNG"
description: "Preserve georeferencing, prepare editable vector groups or calculate pixel dimensions from page size."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["GeoPDF", "SVG", "PNG", "Resolution", "World file"]
sources:
  - title: "QGIS 3.44 · Layout and atlas output"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/print_layout/create_output.html"
---

# Layout export to GeoPDF, SVG and high-resolution PNG

The layout exporter uses page dimensions and map item scales. DPI controls raster dimensions and rasterized effects.

1. Use **Layout → Export as PDF**. **Append georeference information** records map positioning. When available enable **Create Geospatial PDF** for layer structure and choose which attributes to include.

2. GeoPDF creation requires supported GDAL capabilities and unrotated map items. A single combined atlas PDF disables this option. Export individual maps for geospatial output.

![Output structure and resolution](./assets/controls.svg)

3. For **Export as SVG** choose **Export map layers as SVG groups** to keep vector components organized. Text as paths preserves glyph shapes. Text objects remain editable but require the fonts.

4. For **Export as Image** choose PNG and set **Resolution**. Pixels equal page millimeters × DPI ÷ 25.4, rounded. A 210 mm page is about 2480 px wide at 300 DPI, or 4961 px at 600 DPI.

5. Enable **Generate world file** for an image sidecar tied to the reference map. In a multipage layout only the page containing that reference map receives the file.
