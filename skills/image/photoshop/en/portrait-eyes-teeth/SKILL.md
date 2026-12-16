---
name: photoshop-portrait-eyes-teeth
title: "Portrait masks for selective Hue/Saturation and Curves"
description: "Target yellow enamel with Hue/Saturation and lift the iris ring without flattening the pupil or catchlight."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [portrait, teeth whitening, iris, Select People, masks]
sources:
  - title: "Select people in images with Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/make-selections/automatic-color-based-selections/make-precise-selections-using-select-people.html"
  - title: "Adjust hue and saturation in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/adjust-color/color-corrections/apply-a-hue-or-saturation-adjustment.html"
  - title: "Adjust color and tone with Curves adjustment  | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/adjust-color/color-corrections/adjust-color-and-tone-with-curves.html"
---

# Portrait masks for selective Hue/Saturation and Curves

Use **Select People** for an initial feature mask. Separate color and luminosity adjustments so yellow reduction on teeth and midtone contrast in the irises remain independent.

1. Choose **Object Selection (W)**, then **Select people** in the options bar, pick the face and choose **Teeth** if detected. For a small smile outline the enamel with **Lasso (L)**.
2. Add `Layer > New Adjustment Layer > Hue/Saturation`. Target **Yellows**, try **Saturation −25**, then use **Master > Lightness +3** if needed. Paint black over lips and gums on the mask.
3. Deselect and add **Curves** above. Set **128 → 145**, choose **Luminosity** blend mode and invert its white mask with **Cmd+I** (Windows **Ctrl+I**).

![Local masks · Tooth enamel, Iris crescent, Protected pupil](./assets/diagram.svg)

4. Use a soft white **Brush (B)** at **10% Flow** inside each iris. Follow the lower crescent, leaving the pupil, dark outer rim and existing catchlight untouched.
5. At portrait size reduce each layer separately until side teeth still fall into shadow and the two eyes retain their original lighting difference.

![Portrait adjustments · Teeth, Iris, Iris mask](./assets/settings.svg)
