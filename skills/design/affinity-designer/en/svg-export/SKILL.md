---
name: affinity-designer-svg-export
title: "SVG coordinates, transforms, viewBox and IDs"
description: "Control SVG geometry, text portability and the markup available for downstream use."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Set viewBox", "Flatten transforms", "Relative coordinates", "SVG", "IDs"]
sources:
  - title: "Affinity Designer 2 · Export"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ShareSavePrint/export.html"
  - title: "Affinity Designer 2 · Export Settings"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ExportPersona/exportSettings.html"
  - title: "Affinity Designer 2 · Working with SVGs"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ShareSavePrint/createSVG.html"
  - title: "Affinity Designer 2 · Keyboard shortcuts"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# SVG coordinates, transforms, viewBox and IDs

Control SVG geometry, text portability and the markup available for downstream use.

1. Open **File > Export** with **⌥⇧⌘S** (**Ctrl+Alt+Shift+S**) and choose **SVG**. For **Area**, **Selection Only** excludes other objects while **Selection Area** includes overlapping artwork. Enable **Advanced > Set viewBox** to write the export area’s origin and dimensions.

2. Enable **Flatten transforms** to bake positioning into geometry for other viewers. Leave it off for editable transforms. **Relative coordinates** stores relative object positions. **Longer text spans** separately affects text placement.

![SVG coordinates, transforms, viewBox and IDs · Set viewBox · Flatten transforms · Relative coordinates](./assets/controls.svg)

3. Use **Export text as curves** for font independence. For vector-only output simplify unsupported effects first. **Rasterize > Nothing** omits unsupported elements, while **Unsupported properties** can embed raster content.

4. Give layers unique names and enable **Add line breaks** to inspect the SVG. Check emitted `id` values, `url(#…)` references and `viewBox` in the file before binding selectors. Export can generate or rewrite identifiers.
