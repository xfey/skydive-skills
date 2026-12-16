---
name: photoshop-fabric-displacement-map
title: "Displace filter and grayscale displacement maps"
description: "Control horizontal and vertical displacement, map scaling and edge sampling with a grayscale PSD."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Displace, displacement map, fabric, mockup, Smart Filters]
sources:
  - title: "Apply distortion and stylize filters in Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/effects-filters/artistic-stylize-filters/apply-distortion-and-stylize-filters.html"
  - title: "Best way to make displacement maps in Photoshop, wrap anything around any surface - PhotoshopCAFE"
    url: "https://photoshopcafe.com/best-way-to-make-displacement-maps-in-photoshop-wrap-anything-around-any-surface/"
---

# Displace filter and grayscale displacement maps

In an 8-bit map, **128** produces no shift. Darker and lighter values move the sample in opposite directions. A single channel drives both axes.

1. Duplicate the texture with `Image > Duplicate`. Flatten the copy and choose `Image > Mode > Grayscale`, then **8 Bits/Channel**. Match the dimensions of the area to be filtered.
2. Use **Levels** to center neutral areas at **128**. Apply `Filter > Blur > Gaussian Blur` until fine noise disappears but large contours remain. Save the map as a flattened **PSD**.
3. Place the matching artwork with `File > Place Embedded`. Choose `Filter > Distort > Displace`. Start **Horizontal Scale** and **Vertical Scale** at **5–10**. Zero disables an axis, negative values reverse it.

![Displacement · Flat artwork, Soft fold map, Bent print](./assets/diagram.svg)

4. **Stretch To Fit** resizes the map to the filtered area. **Tile** repeats it at its original size. **Repeat Edge Pixels** extends the boundary. **Wrap Around** samples the opposite edge.
5. Confirm and select the PSD. Double-click **Displace** under **Smart Filters** to change scale or reload an edited map. Use lower scales if contours tear.

![Vertical folds · Map blur, Horizontal Scale, Vertical Scale](./assets/settings.svg)

![Fabric print illustrated before and after](./assets/before-after.png)
