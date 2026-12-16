---
name: davinci-resolve-audio-normalization
title: "Clip normalization and Deliver loudness optimization"
description: "Preserve relative clip balance or set separate gains and choose how deliverables meet loudness and peak thresholds."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Normalize Audio Levels", "True Peak", "LUFS", "Audio Normalization"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 969–970, 4055"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=969"
---

# Clip normalization and Deliver loudness optimization

Clip normalization sets gain before mixing. Deliver normalization processes selected outputs after the mix. Peak measures amplitude while integrated LUFS describes program loudness.

1. On Edit (**Shift+4**), select audio clips, right-click → `Normalize Audio Levels`. Choose Sample Peak for stored samples, True Peak for estimated intersample peaks or a loudness standard for perceived level.

2. Under `Set Level` choose `Relative` for one gain change across the selection, preserving balance. `Independent` calculates separate gain for each clip.

3. For peak normalization, **gain = target − measured peak**. Moving a peak from **−9 to −3 dBFS** adds **6 dB** to the entire clip, including noise.

![Shared clip gain, independent clip gain and final output normalization](./assets/diagram.svg)

4. On Deliver (**Shift+8**) open `Audio > Audio Normalization`. Select the output tracks and Standard. Normalize to Standard scales until the first loudness or peak limit is reached.

5. `Optimize to Standard` targets the loudness range while controlling peaks. Leave normalization off for a pre-mastered bus that must retain its measured dynamics.
