---
name: after-effects-posterize-motion-cadence
title: "Posterize Time and nested frame rates"
description: "Set a layer’s update cadence independently of the composition and its outer transforms."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Posterize Time", "on twos", "frame rate", "stop motion"]
sources:
  - title: "Using time effects in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/time-effects.html"
  - title: "After Effects composition basics"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-compositions/composition-settings/composition-basics.html"
---

# Posterize Time and nested frame rates

Posterize Time samples a layer at the specified rate. A composition rate that is an integer multiple of the sampling rate gives evenly spaced holds.

1. For motion driven by transform keys, press **Shift+Cmd+C** (Windows **Shift+Ctrl+C**) and move the attributes to be sampled inside the precomp. For footage with internal motion, apply the effect directly.

2. Keep **Collapse Transformations** off for the nested layer. Put any transforms that should run at the full frame rate on the outer layer.

![24 fps output · Every frame · On twos · On threes](./assets/diagram.svg)

3. Apply `Effect > Time > Posterize Time`. At **24 fps** output, set **Frame Rate 12** for two-frame holds or **8** for three-frame holds.

4. Use **Page Down** to step one frame at a time. The sampled content holds while outer **Position (P)** animation continues to update on each output frame.

5. Alternatively remove the effect, set the inner comp to 12 fps and enable **Advanced > Preserve frame rate when nested or in render queue** in its Composition Settings. Keep the master at 24.
