---
name: final-cut-pro-synchronized-clips
title: "Synchronized clips and dual-system sound"
description: "Align separately recorded audio and suppress the camera reference track."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Synchronize Clips", "waveform", "timecode"]
sources:
  - title: "Apple · Sync audio and video"
    url: "https://support.apple.com/guide/final-cut-pro/sync-audio-and-video-verc1fabc30/mac"
  - title: "Apple · Configure audio channels"
    url: "https://support.apple.com/guide/final-cut-pro/configure-audio-channels-verc1fab5f6/mac"
  - title: "Apple · Audio channels and components"
    url: "https://support.apple.com/guide/final-cut-pro/audio-channels-and-components-verdcd140a/mac"
---

# Synchronized clips and dual-system sound

A synchronized clip combines related picture and sound as one browser item while retaining the original sources.

1. Select the camera and recorder clips in the browser. Choose `Clip > Synchronize Clips` (**⌥⌘G**). Set the name and destination event.

2. Enable `Use audio for synchronization` when both recorded common sound. With locked matching clocks, use custom settings and Timecode instead.

![Align the transient · Camera / Recorder / Sync point](./assets/diagram.svg)

3. For ambiguous waveforms press **M** at a shared transient on each source before syncing. Choose `First Marker on the Clip` and let waveform matching refine the offset.

4. Select `Disable audio components on AV clips` to omit the reference mic from the mix. The external audio stays enabled.

5. Open the synchronized clip with `Clip > Open Clip` to adjust the internal offset. A constant offset calls for a shift. Growing drift points to a clock or rate mismatch.
