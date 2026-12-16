---
name: after-effects-loop-turbulent-displace
title: "Turbulent Displace and seamless evolution cycles"
description: "Tune the distortion field, match Cycle to Evolution and sample it at a separate frame rate."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Turbulent Displace", "Cycle Evolution", "boiling lines", "posterizeTime"]
sources:
  - title: "Apply Distort effects in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/distort-effects.html"
---

# Turbulent Displace and seamless evolution cycles

Evolution advances the distortion pattern. **Cycle Evolution** makes it periodic. Place the returning state one frame beyond the last rendered frame.

1. Apply `Effect > Distort > Turbulent Displace` to a layer or precomp. Leave space around edges for outward displacement.

2. **Amount** sets strength, **Size** sets feature scale and **Complexity** adds fine detail. For subtle movement at 1080p start near **3–10**, **20–60** and **1–2** respectively.

![Evolution • cycle = 1 · 0° · 180° · 360° = 0°](./assets/diagram.svg)

3. Open **Evolution Options**, enable **Cycle Evolution** and set **Cycle (in Revolutions)** to **1**. Keep **Random Seed** and **Offset (Turbulence)** fixed.

4. For a two-second loop at **24 fps**, key **Evolution** linearly from **0x** at frame 0 to **1x** at 48 in a longer comp. The revolution count must match the cycle or an integer multiple of it.

5. For a stepped boil, **Option-click** (Windows **Alt-click**) Evolution’s stopwatch and enter `posterizeTime(8); value`. Set **B** at 0 and **N** at 47 and render the work area.
