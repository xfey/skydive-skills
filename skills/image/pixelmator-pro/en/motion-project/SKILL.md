---
name: pixelmator-pro-motion-project
title: "Motion projects and rendered video export"
description: "Send editable layers to Motion or render a timed composition at the intended frame rate."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Motion Project", "motn", "frame rate", "MP4"]
sources:
  - title: "Export photos, videos, and documents in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pixa7f02d291/mac"
  - title: "Work with video layers in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pix7fee5c66d/mac"
  - title: "Export and share images"
    url: "https://support.pixelmator.com/pixelmator-pro-user-guide/export-and-share-images"
---

# Motion projects and rendered video export

1. Choose `File > Export` (⌘E) and select **Motion Project** (`.motn`) for continued animation in Motion. This exports a project with a timeline.

2. Keep text, basic or complex shapes, image layers and drop shadows separate. These have corresponding Motion support. An opened SVG can also be exported this way.

3. Set **Frame Rate** to match the receiving timeline and **Duration** in seconds. At 24 fps, two seconds span 48 frames. Recheck positions of unsupported treatments in Motion.

![Layer stack / 24 fps × 2 s / 48 frames](./assets/diagram.svg)

4. For a rendered composition select video layers and preview with Space. In **More > Advanced Settings** check delayed starts and whether each clip holds, hides or loops after playback.

5. For video content choose **MP4** for a compressed delivery copy and adjust Quality, Frame Rate and Size. Choose **QuickTime Movie** for its compression type options.

6. Use a rendered copy for fixed playback appearance. Keep the PXD with the Motion project so layer effects can still be revised at the source.
