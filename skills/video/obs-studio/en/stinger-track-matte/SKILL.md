---
name: obs-studio-stinger-track-matte
title: "Track matte layouts and pixel mixing"
description: "Pack a Stinger overlay with a synchronized matte and map grayscale to scene visibility."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Stinger", "Use a Track Matte", "Matte Layout"]
sources:
  - title: "Track Matte Stinger Transitions"
    url: "https://obsproject.com/kb/track-matte-stinger-transitions"
  - title: "OBS Studio · obs-transitions · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-transitions/data/locale/en-US.ini"
---

# Track matte layouts and pixel mixing

A track matte replaces the single picture cut with a moving grayscale mix. The decorative overlay still appears above that mix.

1. In `Scene Transitions` add `Stinger`. Select `Video File`, enable `Use a Track Matte` and open `Matte Layout`.

2. Choose `Same file, side-by-side (stinger on the left, track matte on the right)` for a horizontal pair. Two 1920 × 1080 views need a 3840 × 1080 file.

3. Choose `Same file, stacked (stinger on top, track matte at the bottom)` for 1920 × 2160. A single file keeps both halves on the same decoded frame.

![Side-by-side overlay and matte produce a diagonal split between scenes A and B](./assets/diagram.svg)

4. Black keeps outgoing A, white reveals incoming B. For normalized matte m the mix is **(1−m)A + mB**. `Invert Matte Colors` swaps their roles.

5. With separate files set `Track Matte Video File` and match timing and frame rate to limit drift. `Mask only` uses the matte alone when no overlay is needed.
