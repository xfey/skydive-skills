---
name: photoshop-camera-raw-mask-intersections
title: "Camera Raw masks with Add, Subtract and Intersect"
description: "Combine spatial and range masks, control the luminance transition and inspect partial coverage."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Camera Raw, Masking, Intersect, Luminance Range, sky]
sources:
  - title: "Apply Masking for local adjustments in Camera Raw | Camera Raw"
    url: "https://helpx.adobe.com/camera-raw/desktop/edit-and-enhance-images/masking-and-local-adjustments/masking.html"
  - title: "How to use Range Masks in Lightroom and Camera RAW - Luminosity Masks - PhotoshopCAFE"
    url: "https://photoshopcafe.com/use-range-masks-lightroom-camera-raw-luminosity-masks/"
---

# Camera Raw masks with Add, Subtract and Intersect

Components inside one mask share adjustment sliders. Create a separate mask when the second area needs independent settings.

1. Convert the layer with `Layer > Smart Objects > Convert to Smart Object`. Press **Shift+Cmd+A** (Windows **Shift+Ctrl+A**) for `Filter > Camera Raw Filter`.
2. Open **Masking**. Start with **Select Subject**, **Select Sky** or a gradient. Press **O** to toggle the overlay. **Add** extends coverage, **Subtract** removes it.
3. In the mask’s **…** menu choose **Intersect Mask With > Luminance Range**. Only overlapping areas remain. Drag across the image to sample a range or set the endpoints directly, such as **65–100** for highlights.

![Sky ∩ bright tones · Sky, Bright pixels, Intersection](./assets/diagram.svg)

4. Separate the inner and outer handles to soften the cutoff. For a hue constraint choose **Color Range** and **Shift-click** to sample additional colors.
5. Choose **Subtract > Brush** for local corrections. Lower **Flow** for gradual removal. Hide the overlay with **O** before adjusting **Exposure** or **Highlights**.

![Mask components · Select Sky, Luminance Range, Brush](./assets/settings.svg)
