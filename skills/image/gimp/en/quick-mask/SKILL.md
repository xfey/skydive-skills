---
name: gimp-quick-mask
title: "Quick Mask painting and overlay polarity"
description: "Edit partial selection coverage with paint, gradients and grayscale values."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Toggle Quick Mask", "Shift+Q", "Overlay", "Feathering", "Selections"]
sources:
  - title: "GIMP 3.0 — Toggle Quick Mask"
    url: "https://docs.gimp.org/3.0/en/gimp-quick-mask-toggle.html"
  - title: "GIMP 3.0 — Using Quick Mask Mode"
    url: "https://docs.gimp.org/3.0/en/gimp-using-quickmask.html"
---

# Quick Mask painting and overlay polarity

The default red overlay marks protected areas. Its display opacity is independent of selection strength.

`Select > Toggle Quick Mask` · **Shift+Q**

1. Start from a selection. With no area selected the default overlay covers the whole image.
2. Press **D** to restore black and white. Paint white to add coverage and black to remove it. **X** swaps the swatches.
3. Use gray or a soft brush for partial coverage. A black-to-white gradient creates a continuous transition.

![Protected · Paint white · Partial coverage](./assets/diagram.svg)

4. Right-click the lower-left Quick Mask button to change overlay color or which areas it indicates. Check polarity before continuing.
5. Press **Shift+Q** again. The moving outline shows roughly the 50% boundary, while softer values remain active.
