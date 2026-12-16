---
name: affinity-photo-live-range-masks
title: "Live masks for hue, luminosity and frequency"
description: "Isolate a hue interval, a tonal band or a scale of detail with a mask that responds to image changes."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Live masks", "Frequency", "Hue Range Mask", "Luminosity Range Mask", "Band-pass Mask"]
sources:
  - title: "Affinity Photo 2 · Live layer masks"
    url: "https://affinity.help/photo2/en-US.lproj/pages/LiveMasks/liveLayerMasks.html"
  - title: "Affinity Photo 2 · Live Hue Range Mask"
    url: "https://affinity.help/photo2/en-US.lproj/pages/LiveMasks/mask_liveHueRange.html"
  - title: "Affinity Photo 2 · Live Luminosity Range Mask"
    url: "https://affinity.help/photo2/en-US.lproj/pages/LiveMasks/mask_liveLuminosityRange.html"
  - title: "Affinity Photo 2 · Live Band-pass Mask"
    url: "https://affinity.help/photo2/en-US.lproj/pages/LiveMasks/mask_liveBandPass.html"
---

# Live masks for hue, luminosity and frequency

Isolate a hue interval, a tonal band or a scale of detail with a mask that responds to image changes.

1. Choose **Layer > New Live Mask Layer**. For **Hue Range Mask**, sample with **Hue Picker**. Drag the central arc to rotate all four nodes or a side arc to shift one transition pair.

2. For **Luminosity Range Mask**, the graph runs from shadows to highlights. Lower both ends while keeping the center high to reveal midtones. Clear **Linear** to smooth transitions.

![Live masks for hue, luminosity and frequency · Hue Range Mask · Luminosity Range Mask · Band-pass Mask](./assets/controls.svg)

3. For **Band-pass Mask**, use **Low Band** and **High Band** to isolate detail frequencies. Lower parts of the **Intensity Map** to suppress the response in those tones.

4. **Invert output** exchanges hidden and revealed areas. **Blur Radius** softens the resulting edges. Double-click its thumbnail to edit the mask. **Merge** combines it with the layer below.
