---
name: final-cut-pro-paste-attributes
title: "Paste Attributes, keyframe timing and presets"
description: "Transfer selected parameters to clips of different lengths."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Paste Attributes", "Stretch to Fit", "video effects preset"]
sources:
  - title: "Apple · Copy effects between clips"
    url: "https://support.apple.com/guide/final-cut-pro/copy-effects-between-clips-ver3029fc422/mac"
  - title: "Apple · Save video effects presets"
    url: "https://support.apple.com/guide/final-cut-pro/save-video-effects-presets-ver462c2078f/mac"
  - title: "Apple · Copy and paste keyframes"
    url: "https://support.apple.com/guide/final-cut-pro/copy-and-paste-keyframes-verc32e6a04c/mac"
---

# Paste Attributes, keyframe timing and presets

Keyframe timing can preserve offsets or scale proportionally to the new duration.

1. Copy a timeline clip with **⌘C**. Select the recipients and choose `Edit > Paste Attributes` (**⇧⌘V**). Expand Video or Audio Attributes and select only the required rows.

2. Choose `Maintain` to retain keyframe offsets from the start. A point two seconds in remains at two seconds on a longer clip.

![Copy four seconds onto six · Source / Maintain / Stretch to Fit](./assets/diagram.svg)

3. Choose `Stretch to Fit` to scale timing. A point halfway through four seconds moves to three seconds on a six-second target.

4. Use **⌥⌘V** for Paste Effects without selection of individual attributes. Use **⇧⌘X** to remove specific attributes.

5. For repeat use choose `File > Save Video Effects Preset`, select parameters and a category, then find the preset with **⌘5**.
