---
name: after-effects-shutter-angle-blur
title: "Motion blur — shutter angle, phase and sampling"
description: "Set the exposure window for transform animation or estimate motion blur from footage pixels."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Motion Blur", "Shutter Angle", "Shutter Phase", "Pixel Motion Blur"]
sources:
  - title: "Assorted animation tools in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/assorted-animation-tools/assorted-animation-tools.html"
  - title: "Using time effects in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/time-effects.html"
  - title: "School of Motion • Should You Use Motion Blur in After Effects?"
    url: "https://schoolofmotion.com/blog/motion-blur-after-effects"
---

# Motion blur — shutter angle, phase and sampling

A layer traveling 80 px per frame blurs roughly 40 px at a 180° shutter during constant motion.

1. Animate **Position** with linear keys. Enable **Motion Blur** on the layer and the matching composition switch above the Timeline. Use **F4** to show switches if hidden.

2. Open **Composition Settings** with **Cmd+K** (Windows **Ctrl+K**). Under **Advanced** set **Shutter Angle 180°**, **Shutter Phase −90°**.

![Centered exposure · 90° • −45° · 180° • −90° · 360° • −180°](./assets/diagram.svg)

3. Use a phase of minus half the angle to center exposure on the current frame. Compare **90° / −45°** for shorter streaks with **360° / −180°** for a full frame of exposure.

4. If fast 3D rotation produces repeated contours, raise **Samples Per Frame** from **16** to **32**. For adaptive 2D sampling increase **Adaptive Sample Limit** when necessary.

5. For motion already inside footage use `Effect > Time > Pixel Motion Blur`, **Shutter Control > Manual**. Inspect crossings where estimated motion vectors can tear edges.

![90° shutter  /  360° shutter](./assets/preview.png)
