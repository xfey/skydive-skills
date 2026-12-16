---
name: photoshop-selective-color-skin
title: "Selective Color ranges and Relative versus Absolute adjustments"
description: "Adjust CMYK components within individual color families and limit the effect with a layer mask."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Selective Color, skin tone, Reds, Yellows, Relative]
sources:
  - title: "Make selective color adjustments in Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/adjust-color/selective-color-adjustments/make-selective-color-adjustments.html"
  - title: "Add and edit layer masks in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-masks/layer-masks/add-layer-masks.html"
---

# Selective Color ranges and Relative versus Absolute adjustments

Selective Color provides CMYK controls even in RGB documents. The **Colors** menu selects which pixels respond to the sliders.

1. Choose `Layer > New Adjustment Layer > Selective Color`. In **Properties** select a hue family or **Whites**, **Neutrals** or **Blacks** for a tonal range.
2. **Relative** changes each component in proportion to its existing amount. With 50% magenta, **+10%** gives **55%**. **Absolute** adds percentage points, giving **60%**.

![Relative vs Absolute · Magenta 50%, Relative +10 → 55%, Absolute +10 → 60%](./assets/diagram.svg)

3. Increase **Cyan**, **Magenta** or **Yellow** to counter red, green or blue respectively. **Black** adjusts density. A starting skin correction in **Reds** is Cyan **+4%**, Magenta **−6%**.
4. Use **Color** mode to preserve luminosity. Select the white mask, invert with **Cmd+I** (Windows **Ctrl+I**) and paint white to restrict the correction. Separate layers allow different masks for different ranges.

![Skin adjustments · Reds, Reds, Yellows](./assets/settings.svg)
