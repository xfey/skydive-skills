---
name: audacity-click-repair
title: "Click Removal, sample Repair and Clip Fix"
description: "Distinguish scattered spikes, a short damaged interval and flattened peaks by waveform shape."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Click Removal", "Repair", "Clip Fix"]
sources:
  - title: "Audacity Manual · Click Removal"
    url: "https://manual.audacityteam.org/man/click_removal.html"
  - title: "Audacity Manual · Repair"
    url: "https://manual.audacityteam.org/man/repair.html"
  - title: "Audacity Manual · Clip Fix"
    url: "https://manual.audacityteam.org/man/clip_fix.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Click Removal, sample Repair and Clip Fix

All three effects are under `Effect > Noise Removal and Repair`. The right selection length depends on the type of damage.

1. For scattered impulses, select **more than 4096 samples** and open `Click Removal`. A shorter range provides too little context for detection.

2. Lower `Threshold (lower is more sensitive)` for subtler clicks. Increase `Max Spike Width (higher is more sensitive)` for wider ones, watching for attacks misidentified as clicks.

3. For one defect, zoom to samples and select only the damage, **128 samples maximum** (2.67 ms at 48 kHz). `Repair` interpolates from neighboring audio.

![Click Removal > 4096 samples · Repair ≤ 128 samples · Clip Fix Estimate lost peak](./assets/diagram.svg)

4. Leave intact samples on at least one side. Render any clip stretching before using `Repair`.

5. For flattened crests use `Clip Fix`. `Threshold of Clipping (%)` locates near-maximum samples. The default −9 dB reduction reserves room for estimated peaks.
