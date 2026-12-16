---
name: capture-one-exposure-hdr
title: "Exposure, HDR recovery and clipping warnings"
description: "Exposure shifts the whole tonal scale. The High Dynamic Range tool redistributes tones within one file."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Exposure", "High Dynamic Range", "Exposure Warning"]
sources:
  - title: "The High Dynamic Range tool overview"
    url: "https://support.captureone.com/hc/en-us/articles/360002610558-The-High-Dynamic-Range-tool-overview"
  - title: "Auto adjust HDR"
    url: "https://support.captureone.com/hc/en-us/articles/360002610598-Auto-adjust-HDR"
  - title: "Capture One Preferences/Settings: The Exposure tab"
    url: "https://support.captureone.com/hc/en-us/articles/360002487818-Capture-One-Preferences-Settings-The-Exposure-tab"
  - title: "Adjusting brightness in the Exposure tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002609938-Adjusting-brightness-in-the-Exposure-tool"
---

# Exposure, HDR recovery and clipping warnings

Exposure shifts the whole tonal scale. The High Dynamic Range tool redistributes tones within one file.

1. In **Adjust > Exposure**, change Exposure in stops. **+1 EV** doubles the linear exposure value. Use **Brightness** for a stronger effect on midtones.

2. Toggle **Exposure Warnings** with **⌘E** (Windows **Ctrl+E**). In **Settings > Exposure** set the highlight threshold and enable shadow warnings separately. The default highlight limit is **250**.

![Exposure (+1 EV · ×2) · Highlight + Shadow (Compress extremes) · White + Black (Set the extremes)](./assets/controls.svg)

3. Under **High Dynamic Range**, pull **Highlight** left to recover bright detail and **Shadow** right to open dark areas. Fully clipped channels have no recorded detail to restore.

4. Adjust **White** and **Black** last to control the brightest and darkest ends without undoing all the broader tonal recovery. A warning marks the chosen threshold, which can precede clipping.
