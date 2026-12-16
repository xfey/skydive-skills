---
name: premiere-pro-lumetri-lut-stack
title: "Lumetri LUTs: Input, Creative Look and .cube Export"
description: "Place technical and creative LUTs in the processing order and export a reusable color transform."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "26.x"
category: video
lang: en
os: [macos, windows]
tags: ["LUT", "Lumetri Color", "Creative Look", ".cube"]
sources:
  - title: "Add Look-up Tables in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/add-color-effects/add-look-up-tables.html"
  - title: "Create and edit multiple Lumetri Color effects in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/color-correction-fundamentals/create-and-edit-multiple-lumetri-color-effects.html"
  - title: "Save and export Look-up Tables in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/add-color-effects/save-or-export-look-up-tables.html"
---

# Lumetri LUTs: Input, Creative Look and .cube Export

A LUT maps input colors to output colors. Its expected gamut and transfer function determine where it belongs.

1. Select the clip and open **Window > Lumetri Color > Basic Correction > Input LUT > Browse**. Pick a technical LUT only when the incoming signal matches its expected input.

2. If sequence color management already converts the source, leave a duplicate technical LUT off. Adjust exposure and balance before applying a display-referred look.

3. Under **Creative > Look** choose a look or browse for a file. **Intensity** at 0 removes its contribution and 100 applies its nominal strength.

![Color processing order within Lumetri](./assets/controls.svg)

4. Use the **fx** menu > **Add Lumetri Color Effect** to separate stages. Rename instances and drag effect headings in **Effect Controls** (**Shift+5**) to change their top-to-bottom order.

5. Select the required instance and use the Lumetri panel menu > **Export .cube**. A color table cannot encode masks, vignettes, tracking or time-varying keyframes.
