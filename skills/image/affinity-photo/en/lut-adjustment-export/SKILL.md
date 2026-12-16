---
name: affinity-photo-lut-adjustment-export
title: "LUT loading, inference and .cube export"
description: "Apply a color transform, infer it from aligned before and after images or export an adjustment stack as a LUT."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["LUT", ".cube", "Infer LUT", "Adjustments", "Export LUT", "Load LUT"]
sources:
  - title: "Affinity Photo 2 · LUT adjustment"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Adjustments/adjustment_3dLut.html"
  - title: "Affinity Photo 2 · Exporting custom adjustments as LUTs"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Adjustments/export_3dLut.html"
  - title: "Affinity Photo 2 · Applying adjustments"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Adjustments/adjustment_applying.html"
---

# LUT loading, inference and .cube export

Apply a color transform, infer it from aligned before and after images or export an adjustment stack as a LUT.

1. Choose **Layer > New Adjustment Layer > LUT**. Click **Load LUT**, choose a file and use the layer’s **Opacity** to mix the transform with the input.

2. For **Infer LUT**, open the target first. Select the unadjusted reference, then its adjusted export. Keep dimensions and alignment identical so matching positions describe the same source pixels.

![LUT loading, inference and .cube export · Adjustments · Export LUT · Load LUT](./assets/controls.svg)

3. To build a reusable table, combine global color adjustments. A LUT maps input colors to output colors. Local masks, sharpening radii and geometry cannot travel as spatial instructions.

4. Use **File > Export LUT**, enter a **Title** and choose **.cube** under **Format**. Increase **Quality** for a more complex table, then click **Export**.
