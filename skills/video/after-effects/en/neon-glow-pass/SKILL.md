---
name: after-effects-neon-glow-pass
title: "Glow and Optical Glow — thresholds and compositing"
description: "Isolate a glow pass, balance radius and intensity and control highlight rolloff in the optional plug-in."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Glow", "Optical Glow", "highlight rolloff", "additive compositing"]
sources:
  - title: "Stylize effects in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/stylize-effects.html"
  - title: "School of Motion • Tutorial: Make a Better Glow in After Effects"
    url: "https://schoolofmotion.com/blog/glows-after-effects"
  - title: "Maxon • Optical Glow"
    url: "https://help.maxon.net/rg/en-us/Content/html/02-optical-glow.html"
---

# Glow and Optical Glow — thresholds and compositing

Glow selects pixels by color or alpha. Threshold limits the contributing pixels, Radius sets the spread and Intensity sets brightness.

1. Set **16 bpc** or **32 bpc** in `File > Project Settings > Color`. Duplicate the source with **Cmd+D** (Windows **Ctrl+D**) to control the glow separately. Allow room around the edges.

2. On the upper copy apply `Effect > Stylize > Glow`. Choose **Glow Based On > Color Channels**, **Glow Threshold 55%**, **Glow Radius 10**, **Glow Intensity 0.8**.

![Light spread · Core · Near glow · Wide halo](./assets/diagram.svg)

3. Set **Composite Original** and **Glow Operation** to **None**, then set the layer’s blending mode to **Add**. Duplicate that glow pass and set **Radius 65**, **Intensity 0.3**. Reduce the wide pass first if the background washes out.

4. For Maxon’s optional **Optical Glow**, start with an untreated duplicate. Search **Effects & Presets** for `Optical Glow`, match **My Footage Is** to the source and set **Glow Only 100%** with layer mode **Add**.

5. Raise **Highlights Only** to exclude dim detail, then balance **Size** and **Amount**. Increase **Highlight Rolloff** if the bright core turns white.

![Core only  /  Core and halo](./assets/preview.png)
