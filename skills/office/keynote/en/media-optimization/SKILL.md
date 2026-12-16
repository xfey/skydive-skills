---
name: keynote-media-optimization
title: "Media import settings for ProRes, HEVC and HEIC"
description: "Control automatic conversions on import and distinguish them from reducing existing media."
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Adding Media", "Optimize media for older devices", "HEVC", "HEIC", "ProRes"]
sources:
  - title: "Set movie and image formats for Keynote presentations on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/tan12af068f9/mac"
  - title: "Reduce a presentation’s file size in Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/tand16e52f8w/14.3/mac/1.0"
---

# Media import settings for ProRes, HEVC and HEIC

Control automatic conversions on import and distinguish them from reducing existing media.

1. Open `Keynote > Settings > General > Adding Media` before inserting files. These preferences apply only to media added after the change.

2. Clear both optimization checkboxes to retain the original codecs and image formats. Playback then depends on the receiving device’s format support.

3. Enable only **Optimize media for iPhone, iPad, and Apple Vision Pro** to keep HEVC and HEIC while converting ProRes to HEVC, with H.264 as fallback.

![Both off — Original format · Mobile devices — ProRes to HEVC · Older devices — H.264 and SDR](./assets/diagram.svg)

4. Enable only **Optimize media for older devices** to convert HEVC and ProRes to H.264 and HEIC to compatible images. HDR becomes SDR. Select both to cover other unsupported formats too.

5. For clips already in a presentation use `File > Reduce File Size`. H.264 replaces transparent areas with black, so preserve the original format for alpha overlays.
