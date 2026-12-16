---
name: final-cut-pro-green-screen-keyer
title: "Green Screen Keyer matte and spill controls"
description: "Refine a chroma key by separating background selection, matte edges and reflected color."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Green Screen Keyer", "Sample Color", "spill"]
sources:
  - title: "Apple · Use the Green Screen Keyer effect"
    url: "https://support.apple.com/guide/final-cut-pro/use-the-green-screen-keyer-effect-ver40b003bc/mac"
  - title: "Apple · Finalize a key"
    url: "https://support.apple.com/guide/final-cut-pro/finalize-a-key-verb8e5eacd/mac"
  - title: "Apple · Create complex masks"
    url: "https://support.apple.com/guide/final-cut-pro/create-complex-masks-verdf1d2b15a/mac"
---

# Green Screen Keyer matte and spill controls

The matte determines transparency. Spill suppression changes the foreground color left along the edge.

1. Place foreground above background. Apply `Green Screen Keyer` from Effects (**⌘5**) to the upper clip. Inspect `View > Matte` in the Video inspector.

2. Choose `Sample Color` and draw a rectangle entirely inside residual screen color. For a manually sampled key, reduce Strength to zero before sampling.

![Screen selection and the resulting matte · Sample Color / Matte / Composite](./assets/diagram.svg)

3. Use `Edges` to draw a short line crossing from retained detail into the removed area. Drag its handles to control edge softness.

4. Raise Fill Holes for gaps in solid white areas. Adjust Edge Distance to protect fine edges. Use Shrink/Expand sparingly to avoid losing fine detail.

5. Return to Composite. Adjust Spill Level for reflected green, then Light Wrap to blend background light into the foreground perimeter.
