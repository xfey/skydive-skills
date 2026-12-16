---
name: davinci-resolve-stabilization-modes
title: "Stabilization motion models and cropping limits"
description: "Choose a motion model and balance camera smoothing, edge crop and correction strength."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Stabilization", "Perspective", "Similarity", "Translation", "Camera Lock"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 1064–1066"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=1064"
---

# Stabilization motion models and cropping limits

The stabilizer estimates camera motion over a clip. Extra degrees of freedom can bend edges if foreground and background move differently.

1. On Edit (**Shift+4**), select one continuous shot → `Inspector > Video > Stabilization`. Choose a mode and click `Stabilize`. Analyze separately across hard cuts.

2. **Translation** corrects horizontal and vertical displacement. **Similarity** adds rotation and uniform scale. **Perspective** also allows projective changes.

3. If straight edges wobble, switch from Perspective to Similarity or Translation and stabilize again. Disable `Zoom` to expose blank borders before deciding how much crop is acceptable.

![Translation, rotation, scaling and independent corner displacement](./assets/diagram.svg)

4. Lower `Cropping Ratio` to allow greater cropping. **1.0** leaves no room for stabilization. Raise `Smooth` to suppress more movement, then click Stabilize again.

5. `Strength` scales the correction. `Camera Lock` attempts to eliminate all motion and disables Cropping Ratio and Smooth. Leave it off to retain deliberate pans.
