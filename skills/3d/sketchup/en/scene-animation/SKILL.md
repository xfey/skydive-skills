---
name: sketchup-scene-animation
title: "Scene timing and animation export"
description: "Sequence views, separate travel from holds and set export framing and line weight."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Animation", "Scene Transitions", "Scene Delay", "MP4"]
sources:
  - title: "SketchUp · Animating Scenes"
    url: "https://help.sketchup.com/en/sketchup/animating-scenes"
  - title: "SketchUp · Creating Scenes"
    url: "https://help.sketchup.com/en/sketchup/creating-scenes"
  - title: "SketchUp · Viewing a Model"
    url: "https://help.sketchup.com/en/sketchup/viewing-model"
---

# Scene timing and animation export

In **Scenes → Show Details**, enable **Include in Animation** for the scenes to play. Use Move Scene Up/Down to set the order. Excluded tabs remain available for manual recall.

- Save **Camera Location** on each camera key view. Additional intermediate scenes steer a path around geometry. Tag changes switch visibility rather than interpolating object positions.

- **View → Animation → Settings** opens **Model Info → Animation**. Enable **Scene Transitions** and set travel time in seconds. Disable transitions for direct cuts.

![Travel  ·  2 s at 24 fps · Hold  ·  0.5 s at 24 fps](./assets/controls.svg)

- **Scene Delay** controls the hold after arrival. At 24 fps, a 2 s transition occupies 48 frames and a 0.5 s delay adds 12 still frames. Use zero delay for continuous motion.

- Select the starting scene → **View → Animation → Play**. For output use **File → Export → Animation** and choose a video such as MP4 or an image sequence.

- In **Options**, choose frame rate and resolution. **Preview Frame Size** reveals aspect-ratio crops. Increase **Line Scale Multiplier** if edges appear too thin at output resolution.
