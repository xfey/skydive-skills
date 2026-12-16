---
name: logic-pro-bounce-project
title: "Project or Section bounce formats and cycle tails"
description: "Set the render range, select offline or realtime processing and handle effect tails for loops and final masters."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Bounce", "PCM", "Dither", "Realtime"]
sources:
  - title: "Apple · Logic Pro · Bounce a project to an audio file"
    url: "https://support.apple.com/guide/logicpro/bounce-a-project-to-an-audio-file-lgcp785a41c3/mac"
  - title: "Apple · Logic Pro · Uncompressed bounce options"
    url: "https://support.apple.com/guide/logicpro/uncompressed-bounce-options-lgcpb7e35135/mac"
  - title: "Apple · Logic Pro · About dithering algorithms"
    url: "https://support.apple.com/guide/logicpro/about-dithering-algorithms-lgcp44da971f/mac"
---

# Project or Section bounce formats and cycle tails

Project bounce renders the main output with inserts and automation. For another output, use the Bnce button on that output strip.

1. Set the cycle for a section or disable it and clear region selections for the project. Press **⌘B** (`File > Bounce > Project or Section`) and inspect Start and End.

2. Select uncompressed PCM for WAVE or AIFF, choose sample rate and resolution, and use Interleaved for one stereo file. Additional destinations can encode compressed copies.

3. Use `Offline` for internal audio and instruments. Choose `Realtime` for external synth audio returning through an aux or live hardware inserts.

![Second pass captures the previous tail](./assets/diagram.svg)

4. `Include Audio Tail` extends the end for decays. For a seamless fixed-length loop, use `Bounce 2nd Cycle Pass` so earlier reflections are present at the start.

5. Choose `Normalize > Off` to retain mastering gain. Apply dither once at final integer bit-depth reduction, such as 24 to 16 bits, if it has not already been applied.
