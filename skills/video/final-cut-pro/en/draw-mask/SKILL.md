---
name: final-cut-pro-draw-mask
title: "Draw Mask points, tangents and animation"
description: "Build a closed matte and animate its contour separately from overall motion."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Draw Mask", "Bézier", "control points"]
sources:
  - title: "Apple · Create complex masks"
    url: "https://support.apple.com/guide/final-cut-pro/create-complex-masks-verdf1d2b15a/mac"
  - title: "Apple · Edit Bezier control points"
    url: "https://support.apple.com/guide/final-cut-pro/edit-bezier-control-points-ver63278968f/mac"
  - title: "Apple · Animate a mask with keyframes"
    url: "https://support.apple.com/guide/final-cut-pro/animate-a-mask-with-keyframes-vercef2b6821/mac"
  - title: "Apple · Mask controls"
    url: "https://support.apple.com/guide/final-cut-pro/mask-controls-verf8949b45e/mac"
---

# Draw Mask points, tangents and animation

Straight points describe corners. Bézier handles describe the direction and curvature between points.

1. Search Effects (**⌘5**) for `Draw Mask`. Apply it to the upper clip and choose Bézier in the Video inspector.

2. Click for corners and drag while placing a point for smooth tangents. Click the first point to close. **⌃-click** a point to change its type.

![Closed Bézier outline · Corner / Smooth point / Tangent](./assets/diagram.svg)

3. Drag a tangent end to reshape the adjacent segment. Spread a few points over broad curves and concentrate them at direction changes.

4. Keyframe `Control Points` when the contour deforms. Move to the next extreme shape and adjust vertices. Use the mask’s Transform controls for rigid motion.

5. Use Feather to soften the edge and Invert Mask to swap kept and removed regions. Check the halfway shape before adding intermediate keys.
