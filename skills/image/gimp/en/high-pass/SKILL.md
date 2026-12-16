---
name: gimp-high-pass
title: "High Pass detail layer and contrast blending"
description: "Separate edge contrast onto a gray layer with independent opacity and masking."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["High Pass", "Texture", "Soft light", "Filters"]
sources:
  - title: "GIMP 3.0 — High Pass"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-high-pass.html"
  - title: "GIMP 3.0 — Layer Modes"
    url: "https://docs.gimp.org/3.0/en/gimp-concepts-layer-modes.html"
---

# High Pass detail layer and contrast blending

High Pass suppresses broad tonal changes. A contrast blend mode turns the gray result into detail enhancement.

`Filters > Enhance > High Pass`

1. Duplicate the layer first and run the filter on the upper copy. View it in Normal mode while tuning.
2. Increase standard deviation until the intended detail appears against gray. Stop before broad shapes dominate.
3. Raise Contrast only as needed. Look for balanced light and dark edges without wide rims.

![Texture · High Pass · Soft light](./assets/diagram.svg)

4. Switch the filtered layer to **Soft light** for subtle enhancement or compare **Hard light** for a stronger effect.
5. Reduce layer opacity and add a mask to exclude noisy areas. Leave the filter editable to revise detail scale.
