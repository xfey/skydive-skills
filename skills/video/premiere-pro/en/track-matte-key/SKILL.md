---
name: premiere-pro-track-matte-key
title: "Track Matte Key: Matte Alpha, Matte Luma and Reverse"
description: "Use a separate track’s transparency or brightness to control foreground visibility."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Track Matte Key", "alpha", "luma", "compositing"]
sources:
  - title: "Keying effects in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/effects-and-transitions-library/keying-effects.html"
  - title: "Apply Motion effect to clips in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/commonly-used-effects/apply-motion-effect.html"
---

# Track Matte Key: Matte Alpha, Matte Luma and Reverse

The effect belongs on the clip being revealed. Another video track supplies the moving matte.

1. Align the background on V1, fill image on V2 and matte on V3. Extend the matte across the required interval.

2. Press **Shift+7** and drag **Video Effects > Keying > Track Matte Key** onto V2. In **Effect Controls** (**Shift+5**) set **Matte** to **Video 3**.

3. Choose **Composite Using > Matte Alpha** for graphics with transparency. Opaque pixels reveal V2 regardless of color. A fully opaque black-and-white file reveals all of V2.

![Luma matte across three tracks](./assets/controls.svg)

4. Use **Matte Luma** for brightness maps. White reveals V2, black exposes V1 and gray mixes them. **Reverse** exchanges the visible and hidden regions.

5. If the matte itself covers the composite, turn off V3 track output while keeping it assigned. Animate **Motion** on V3 to move the aperture or on V2 to move its contents.
