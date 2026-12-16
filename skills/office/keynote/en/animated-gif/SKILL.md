---
name: keynote-animated-gif
title: "Animated GIF frame rate, range and transparency"
description: "Render selected slides into a silent animation with automatic timing for click-driven steps."
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Animated GIF", "Frame Rate", "Auto-advance", "No Fill"]
sources:
  - title: "Create an animated GIF in Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/create-an-animated-gif-tan30ff1f63c/16.0/mac/1.0"
  - title: "Change a slide background in Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/change-a-slide-background-tan52c1cf827/mac"
---

# Animated GIF frame rate, range and transparency

Render selected slides into a silent animation with automatic timing for click-driven steps.

1. Choose `File > Export To > Animated GIF` and enter the first and last slide numbers. Use the same number twice for a single animated slide.

2. Set **Resolution** for output dimensions and **Frame Rate** for temporal detail. Doubling frame rate doubles the frame count over the same duration.

3. Drag **Auto-advance** to set the pacing of steps that normally wait for a click. Change the build duration itself to alter the motion speed.

![Slide range — First to last · Frame Rate — Frames per second · No Fill — Transparent GIF](./assets/diagram.svg)

4. For transparent output first set `Format > Background > Standard > No Fill` or use a transparent background. Then select the transparent background option in GIF export.

5. Click **Next**, enter a name, choose **Where** and click **Export**. GIF contains frames only, so narrated playback requires movie output.
