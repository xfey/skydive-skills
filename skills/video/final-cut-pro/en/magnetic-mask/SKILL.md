---
name: final-cut-pro-magnetic-mask
title: "Magnetic Mask reference frames and edge repair"
description: "Isolate a moving region with positive and negative samples, then correct drift."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Magnetic Mask", "reference frame", "rotoscoping"]
sources:
  - title: "Apple · Add Magnetic Masks"
    url: "https://support.apple.com/guide/final-cut-pro/add-magnetic-masks-ver1d67e3a53/mac"
  - title: "Apple · Edit Magnetic Masks"
    url: "https://support.apple.com/guide/final-cut-pro/edit-magnetic-masks-ver43e886e74/mac"
  - title: "Apple · Add a Magnetic Mask to a video effect"
    url: "https://support.apple.com/guide/final-cut-pro/add-a-magnetic-mask-to-a-video-effect-verb8cd56d13/mac"
  - title: "Larry Jordan · Create Multiple Magnetic Masks in Apple Final Cut Pro 11"
    url: "https://larryjordan.com/articles/create-multiple-magnetic-masks-in-apple-final-cut-pro-11/"
---

# Magnetic Mask reference frames and edge repair

A standalone Magnetic Mask changes transparency. A mask attached to an effect limits that effect.

1. Park on a clearly separated frame. Use `Modify > Add Magnetic Mask` (**⌃⌘M**) for a cutout or add a Magnetic Mask from an effect’s mask menu.

2. Click inside with the Add eyedropper. Use Remove for unwanted regions. Hold **⌥** to swap tools temporarily. **⇧-drag** in the viewer to resize a brush.

![Add, remove and correct drift · Add / Remove / Reference frames](./assets/diagram.svg)

3. Click `Analyze` for the clip or analyze forward or backward. At the first frame with drift add a sample or paint a correction and analyze toward the error.

4. Open the Magnetic Mask Editor with **⌃⌥⌘M**. Yellow dots identify reference frames and white dots brush edits. Use the arrows to revisit samples.

5. Click `Done`. For multiple regions inspect each mask separately before changing the combined mask’s inversion.
