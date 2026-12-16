---
name: final-cut-pro-hold-freeze
title: "Hold segments, freeze frames and reverse motion"
description: "Pause inside a retime or insert a separately trimmable still."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Hold", "Freeze Frame", "Reverse Clip"]
sources:
  - title: "Apple · Create hold segments"
    url: "https://support.apple.com/guide/final-cut-pro/create-hold-segments-ver4c2173c9/mac"
  - title: "Apple · Create freeze frames"
    url: "https://support.apple.com/guide/final-cut-pro/create-freeze-frames-verc6b56b42/mac"
  - title: "Apple · Reverse or rewind clips"
    url: "https://support.apple.com/guide/final-cut-pro/reverse-or-rewind-clips-ver15f879b3/mac"
---

# Hold segments, freeze frames and reverse motion

A hold lives inside the moving clip. A freeze frame has independent timeline edges.

1. Choose `Retime > Hold` (**⇧H**) on a timeline frame for a two-second 0% segment. A selected range holds its first frame for the duration of the range.

2. Drag its retime handle to adjust the pause. The moving source resumes after the hold. **⌥⌘R** resets the selected clip’s retiming.

![One paused frame, two structures · Hold / Freeze Frame / Still](./assets/diagram.svg)

3. Use **⌥F** on a timeline frame for a separate freeze. With a browser source active the freeze connects to the project at the timeline position.

4. Select the still and use **⌃D** for an exact length. Apply a transform to the still independently of the moving clip.

5. For continuous backward playback select the moving clip and choose `Retime > Reverse Clip`. The retime bar now points backward.
