---
name: affinity-designer-slice-formats
title: "Slice formats, DPI and size multipliers"
description: "Set multiple formats on one slice and predict output dimensions at different document resolutions."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["1x", "2x", "3x", "Export Options", "Slices"]
sources:
  - title: "Affinity Designer 2 · Working with slices"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ExportPersona/exportSlices.html"
  - title: "Affinity Designer 2 · Exporting using Export Persona"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ExportPersona/exportPersona.html"
  - title: "Affinity Designer 2 · Export Options panel"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ExportPersona/exportOptionsPanel.html"
  - title: "Affinity Designer 2 · Slices panel (Export Persona only)"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ExportPersona/slicesPanel.html"
---

# Slice formats, DPI and size multipliers

Set multiple formats on one slice and predict output dimensions at different document resolutions.

1. In **Export Persona > Export Options**, use **Defaults** for future slices and **Selection** for the current one. Choose the format and set compression or quality where supported.

2. Expand the entry in **Slices**. The **+** below a format adds another format, such as SVG alongside PNG. The indented **+** below the sizes adds a scale row to that format.

![Slice formats, DPI and size multipliers · 1x · 2x · 3x](./assets/controls.svg)

3. For a 64 px raster slice at **72 DPI**, **1x / 2x / 3x** produce **64 / 128 / 192 px**. At **144 DPI** they produce **32 / 64 / 96 px**. Use an absolute size when a specific pixel dimension is required.

4. Use the export icon at size, format or slice level for just that row or its descendants. **Export Slices (n)** writes every format and size for the checked entries.
