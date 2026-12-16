---
name: final-cut-pro-360-reframe
title: "Reframe 360° video in a flat project"
description: "Animate a virtual view inside spherical footage for a standard export."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["360° video", "Orientation", "Field of View"]
sources:
  - title: "Apple · Add 360-degree clips to standard projects"
    url: "https://support.apple.com/guide/final-cut-pro/add-360-degree-clips-to-standard-projects-verf6c81c24e/mac"
  - title: "Apple · Reorient 360-degree video"
    url: "https://support.apple.com/guide/final-cut-pro/reorient-360-degree-video-ver4c4f3b4e4/mac"
  - title: "Apple · Add video effect keyframes"
    url: "https://support.apple.com/guide/final-cut-pro/add-video-effect-keyframes-ver8e3f20ea/mac"
---

# Reframe 360° video in a flat project

The project projection determines whether viewers can look around. A standard project renders the chosen window.

1. Add a recognized 360° clip to a standard project. Open `Video inspector > Orientation > Mapping` (**⌘4**) and choose Normal to retain straight lines.

2. Adjust Tilt, Pan and Roll to aim and level the virtual camera. Increase Field of View to include more of the sphere. Normal mapping tops out at 125° for 16:9.

![Two fields of view · Narrow / Wide / Camera](./assets/diagram.svg)

3. Set keyframes for the orientation values. Move forward, change the view and use Video Animation (**⌃V**) to adjust the timing of the move.

4. Choose Tiny Planet to project the entire sphere onto a plane. For navigable delivery use a 360° project and adjust Reorient rather than exporting this crop.
