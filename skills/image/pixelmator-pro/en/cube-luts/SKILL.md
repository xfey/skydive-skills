---
name: pixelmator-pro-cube-luts
title: "Import CUBE LUTs and export adjustments as a LUT"
description: "Apply 1D or 3D tables, approximate them with editable controls and transfer a grade between apps."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["LUT", "CUBE", "Color Adjustments"]
sources:
  - title: "Apply LUTs in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-sg/guide/pixelmator-pro/pixb0deeff19/mac"
  - title: "Apply color adjustment presets in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-ca/guide/pixelmator-pro/pix20726fa4e/mac"
---

# Import CUBE LUTs and export adjustments as a LUT

1. Press `A` on the target layer and enable **LUT**. Use its collection menu for a built-in table or `More > Choose LUT` for a local file.

2. Select a 1D or 3D `.cube` file and click **Choose**. The custom table joins the library. A 3D table can make each output channel depend on all three inputs.

3. Adjust **Intensity** to blend the transformed and original colors. Use the input profile and tone encoding the table was designed for.

![Original / 50% intensity / Full LUT](./assets/diagram.svg)

4. Choose `Options > Convert LUT to Adjustments` to approximate the look with editable controls. Compare saturated colors and extreme tones before removing the original version.

5. Select a graded layer, enable LUT and choose `Options > Export Adjustments as LUT`. Name the table and click **Export** to share the color mapping.

6. Equal input colors map alike regardless of position. Keep masks, grain and vignettes separate. For editable Pixelmator controls save an adjustments preset instead.
