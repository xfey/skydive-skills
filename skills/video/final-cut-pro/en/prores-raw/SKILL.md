---
name: final-cut-pro-prores-raw
title: "ProRes RAW decoding before color correction"
description: "Set RAW interpretation, white balance and the conversion path before grading."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["ProRes RAW", "RAW to Log", "ISO"]
sources:
  - title: "Apple · Adjust ProRes RAW camera settings"
    url: "https://support.apple.com/guide/final-cut-pro/adjust-prores-raw-camera-settings-ver3eb60032c/mac"
  - title: "Apple · Use built-in camera LUTs to color correct ProRes RAW video"
    url: "https://support.apple.com/guide/final-cut-pro/built-camera-luts-color-correct-prores-raw-ver5d55de8fd/mac"
  - title: "Apple · Color correct ProRes RAW video directly without LUTs"
    url: "https://support.apple.com/guide/final-cut-pro/color-correct-prores-raw-video-luts-ver0f06b3329/mac"
---

# ProRes RAW decoding before color correction

Available decode controls depend on the recording device and its metadata.

1. Select a ProRes RAW source. In the Info inspector (**⌘4**) click `Modify ProRes RAW Settings`. Choose Standard processing for built-in conversion.

2. Read the captured ISO separately from editable ISO. On supported clips adjust exposure offset by up to one stop in either direction.

![RAW to Log workflow · RAW decode / RAW to Log / Camera LUT / Grade](./assets/diagram.svg)

3. Clear `As Shot White Balance` when available to adjust temperature. Place these corrections before a display transform so later grades use the adjusted data.

4. For a Log workflow choose a RAW to Log profile and its matching camera LUT. For direct linear grading set both RAW to Log and Camera LUT to None.
