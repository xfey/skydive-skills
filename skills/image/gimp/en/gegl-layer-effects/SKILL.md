---
name: gimp-gegl-layer-effects
title: "Non-destructive GEGL layer effects and order"
description: "Reopen filters from the fx list, change their order and distinguish merging from hiding."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Gaussian Blur", "GEGL", "Layer Effects", "fx", "Merge filter"]
sources:
  - title: "GIMP 3.0 — Layer Effects"
    url: "https://docs.gimp.org/3.0/en/gimp-using-layer-effects.html"
  - title: "GIMP 3.0 — Common Features"
    url: "https://docs.gimp.org/3.0/en/gimp-filters-common.html"
  - title: "GIMP - GIMP 3.0 Release Notes"
    url: "https://www.gimp.org/release-notes/gimp-3.0.html"
---

# Non-destructive GEGL layer effects and order

In 3.0 compatible filters remain editable in XCF. In 2.10 confirming a filter wrote the result directly to pixels.

`Filters > Blur > Gaussian Blur`

1. Choose a single layer first. Leave **Merge filter** unchecked in a compatible dialog and confirm with **OK**.
2. Click **fx** beside the layer name. Select the effect and use the edit button to reopen its parameters. Toggle its eye for a comparison.
3. New effects enter at the top. Rendering proceeds bottom up. Use the arrows to compare sharpening before and after blur.

![Base layer · Effect stack · Edit or merge](./assets/diagram.svg)

4. Removing one row discards that effect. Merging down bakes the entire effect stack on that layer into pixels.
5. Filters requiring an auxiliary image can force merging in 3.0. Duplicate the layer before these operations. Keep the editable XCF for future changes.
