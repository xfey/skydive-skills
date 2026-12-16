---
name: affinity-photo-sharpen-high-pass
title: "Clarity, Unsharp Mask and High Pass sharpening"
description: "Choose local contrast, thresholded edge sharpening or a neutral-gray detail layer."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Sharpen", "Threshold", "Clarity", "Unsharp Mask", "High Pass"]
sources:
  - title: "Affinity Photo 2 · Clarity"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Filters/filter_clarity.html"
  - title: "Affinity Photo 2 · High Pass"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Filters/filter_highPass.html"
  - title: "Affinity Photo 2 · Unsharp Mask"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Filters/filter_unsharpMask.html"
  - title: "Affinity Photo 2 · Keyboard shortcuts"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Clarity, Unsharp Mask and High Pass sharpening

Choose local contrast, thresholded edge sharpening or a neutral-gray detail layer.

1. Open **Layers > Live Filters**. Use **Clarity > Strength** for local contrast. Judge fine sharpening at 100% zoom so display scaling does not average away the edge response.

2. In **Unsharp Mask**, small **Radius** targets fine detail. **Factor** sets added contrast. Raise **Threshold** so low-contrast grain falls below the sharpening cutoff.

![Clarity, Unsharp Mask and High Pass sharpening · Clarity · Unsharp Mask · High Pass](./assets/controls.svg)

3. For **High Pass**, duplicate the pixel layer with **⌘J** (**Ctrl+J**). Nest the live filter on the copy, enable **Monochrome** and increase radius until the desired edges stand out from gray.

4. Set the duplicate to **Soft Light** or **Overlay** so neutral gray drops out. Lower the duplicate’s opacity for less contrast or reduce radius for narrower halos.
