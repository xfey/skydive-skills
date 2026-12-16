---
name: capture-one-levels
title: "Auto Levels, channel mode and output limits"
description: "The lower Levels handles define the input interval. The upper pair sets the destination values."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Levels", "Auto Levels", "Target Levels", "Channel Mode"]
sources:
  - title: "Setting Levels mode"
    url: "https://support.captureone.com/hc/en-us/articles/360002610958-Setting-Levels-mode"
  - title: "Auto adjusting brightness and contrast in the Levels tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002611678-Auto-adjusting-brightness-and-contrast-in-the-Levels-tool"
  - title: "Capture One Preferences/Settings: The Exposure tab"
    url: "https://support.captureone.com/hc/en-us/articles/360002487818-Capture-One-Preferences-Settings-The-Exposure-tab"
  - title: "Adjusting output levels"
    url: "https://support.captureone.com/hc/en-us/articles/360002603497-Adjusting-output-levels"
---

# Auto Levels, channel mode and output limits

The lower Levels handles define the input interval. The upper pair sets the destination values.

1. Open **Levels > … > Preferences > Exposure**. For Auto Levels and the pickers choose combined **RGB** for shared endpoints or separate channels to neutralize color casts.

2. Set **Target Levels** for output and **Auto Levels Clipping Thresholds** for trimming. Each end defaults to 0.10% of pixels. Lower it to retain more extreme tones.

![Input (Black · mid · white) · Channel Mode (RGB or R · G · B) · Output (0–255 → 8–245)](./assets/controls.svg)

3. Click **A** on Levels. For manual changes switch tabs, drag the lower endpoints toward the histogram and move the middle handle to remap midtones.

4. To compress output, raise the upper black handle to **8** and lower white to **245**, for example. Moving these on one channel tints shadows or highlights.
