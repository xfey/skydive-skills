---
name: final-cut-pro-optimized-proxy
title: "Optimized media, proxies and viewer quality"
description: "Choose editing media and distinguish file switching from reduced viewer resolution."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Transcode Media", "Proxy Preferred", "ProRes"]
sources:
  - title: "Apple · Create optimized and proxy files"
    url: "https://support.apple.com/guide/final-cut-pro/create-optimized-and-proxy-files-verb8e5f6fd/mac"
  - title: "Apple · Control playback quality"
    url: "https://support.apple.com/guide/final-cut-pro/control-playback-quality-ver2fd7a8b94/mac"
  - title: "Apple · Export final mastering files"
    url: "https://support.apple.com/guide/final-cut-pro/export-final-mastering-files-ver0192a47b8/mac"
  - title: "Apple · Final Cut Pro 11.2 · Control playback quality"
    url: "https://support.apple.com/guide/final-cut-pro/control-playback-quality-ver2fd7a8b94/11.2/mac/15.6"
  - title: "Apple · Final Cut Pro release notes"
    url: "https://support.apple.com/en-us/102825"
---

# Optimized media, proxies and viewer quality

Optimized files use ProRes 422. Proxy files can reduce both decoding load and frame dimensions.

1. Select browser clips and choose `File > Transcode Media`. Enable optimized media or proxy media. Already efficient sources can have the optimized option dimmed.

2. ProRes Proxy favors editing. For smaller files use H.264 on version 11 or HEVC from 12.3. A 50% proxy of 3840 × 2160 is 1920 × 1080.

![Playback media choices · Camera file / Optimized / ProRes 422 / 50% proxy / 1920 × 1080](./assets/diagram.svg)

3. Under viewer `View > Media Playback`, Proxy Preferred falls back to optimized or original files. Proxy Only exposes missing proxies. Check transcodes with **⌘9**.

4. `Better Performance` under Quality reduces viewer resolution. For finishing switch playback to `Optimized/Original` and use Better Quality for full-resolution inspection.
