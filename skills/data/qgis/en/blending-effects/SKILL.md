---
name: qgis-blending-effects
title: "Layer blending, feature blending and draw effects"
description: "Choose where colors combine and control the order of shadows, glows and source drawing."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Feature", "Layer", "Draw Effects", "Layer Rendering", "Multiply"]
sources:
  - title: "QGIS 3.44 · Vector layer properties"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/vector_properties.html#layer-rendering"
  - title: "QGIS 3.44 · General tools"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/introduction/general_tools.html"
---

# Layer blending, feature blending and draw effects

The two blending controls use different backdrops. Overlap inside one layer can look different from overlap with the map below.

1. In **F7 → Symbology → Layer Rendering** use the **Feature** blend mode to mix each feature with those already drawn in the layer. Overlapping areas can accumulate color.

2. Use the **Layer** mode to combine the rendered layer as a whole with lower layers. Layer opacity fades this composite, while symbol opacity affects individual marks.

![Where colors combine](./assets/controls.svg)

3. **Multiply** darkens and leaves white neutral. **Screen** lightens and leaves black neutral. Compare the modes with base opacity fixed so the backdrop stays comparable.

4. Enable **Draw Effects** and open the effects stack. Place **Drop Shadow** below the source drawing, set offset and blur, or use **Outer Glow** for an edge effect without directional offset.
