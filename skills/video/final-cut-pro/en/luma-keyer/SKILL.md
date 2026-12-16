---
name: final-cut-pro-luma-keyer
title: "Luma Keyer thresholds and transparency"
description: "Build transparency from brightness when a color sample cannot separate layers."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Luma Keyer", "Matte Tools", "luminance"]
sources:
  - title: "Apple · Use the Luma Keyer effect"
    url: "https://support.apple.com/guide/final-cut-pro/use-the-luma-keyer-effect-ver40b0028e/mac"
  - title: "Apple · Finalize a key"
    url: "https://support.apple.com/guide/final-cut-pro/finalize-a-key-verb8e5eacd/mac"
  - title: "Apple · Choose a blend mode"
    url: "https://support.apple.com/guide/final-cut-pro/choose-a-blend-mode-ver42a1361eb/mac"
---

# Luma Keyer thresholds and transparency

The luma graph isolates a brightness range. Its transition bands create partial transparency.

1. Connect the foreground above a background with **Q**. Apply `Luma Keyer` from Effects (**⌘5**) and choose the Matte view.

2. Move the luma graph handles while watching the matte. Keep desired detail white and the area to remove black. Invert when these are reversed.

![Brightness → opacity · Hard threshold / Soft transition](./assets/diagram.svg)

3. Widen the slope to retain soft gray edges. Narrow it for a hard threshold. Use Matte Tools to fill small holes or contract the boundary.

4. Switch to Composite and adjust Light Wrap after the matte is clean. Use a separate Draw Mask to exclude unrelated areas with the same brightness.
