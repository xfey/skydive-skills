---
name: reaper-loudness-normalization
title: "LUFS-I normalization and true-peak limiting"
description: "Calculate gain from a loudness target and control peaks across separate or related files."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Normalize", "LUFS-I", "True peak", "Brickwall limit"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 416"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=416"
  - title: "REAPER Videos · Post Processing Render"
    url: "https://www.reaper.fm/videos.php#M7QW3CTxWXo"
  - title: "Cockos · REAPER User Guide 7.86 · p. 418"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=418"
---

# LUFS-I normalization and true-peak limiting

1. Open `File > Render…` **⌥⌘R** (**Ctrl+Alt+R**) and click `Postprocess…`. Earlier v7 versions group these controls under `Normalize/Limit/Fade…`.

2. Enable `Normalize to` and select `LUFS-I`. Enter the delivery target. Integrated loudness uses the full render range, so changing the bounds can change the gain.

3. For example, −20 LUFS-I to −16 LUFS-I requires about +4 dB. A −3 dBTP input peak would reach +1 dBTP before limiting.

![Example • −16 LUFS-I target](./assets/diagram.svg)

4. Enable `Brickwall limit` and choose `True peak`. Set the specified ceiling, for example −1 dBTP. The limiter reduces peaks after the level change.

5. Use `Normalize each file separately` for independent programs. For stems choose `Normalize as if files play together (common gain)` to preserve their gain relationships before limiting.

6. Read final LUFS-I and true peak in the render statistics. Heavy limiting can lower the achieved loudness, and lossy encoding can introduce additional peaks.
