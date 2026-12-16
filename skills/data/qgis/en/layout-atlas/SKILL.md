---
name: qgis-layout-atlas
title: "Atlas generation, map control and filename expressions"
description: "Iterate coverage features, adjust each map extent and derive page labels and export names."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Coverage layer", "Controlled by Atlas", "Export Atlas", "Atlas", "Generate an atlas"]
sources:
  - title: "QGIS 3.44 · Layout and atlas output"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/print_layout/create_output.html#generate-an-atlas"
  - title: "QGIS 3.44 · Layout map item"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/print_layout/layout_items/layout_map.html#controlled-by-atlas"
---

# Atlas generation, map control and filename expressions

Each accepted coverage feature produces one layout iteration, which can contain multiple pages.

1. In the print layout open the **Atlas** panel and enable **Generate an atlas**. Choose **Coverage layer**, then filter and sort its features. **Hidden coverage layer** hides its drawing while retaining iteration.

2. Select the map item and enable **Controlled by Atlas**. Choose margin for variable polygon sizes, **Predefined scale (best fit)** for standard denominators or **Fixed scale** for constant zoom. Leave overview maps uncontrolled.

![One layout per coverage feature](./assets/controls.svg)

3. Set **Page name** from a coverage field. In a label use `[% attribute(@atlas_feature,'name') %]`. For **Output filename expression** use `'map_' || to_string(@atlas_featurenumber)` to generate distinct names.

4. Use **Atlas → Preview Atlas** to step through features. Choose **Export Atlas as Images** for separate files or **Export Atlas as PDF**. Single-file PDF export bypasses per-feature filenames.
