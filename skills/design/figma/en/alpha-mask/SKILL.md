---
name: figma-alpha-mask
title: "Mask types, layer order and alpha gradients"
description: "Control mask boundaries and opacity falloff while editing the image crop independently."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [alpha mask, gradient, image crop, mask group]
sources:
  - title: "Masks"
    url: "https://help.figma.com/hc/en-us/articles/360040450253-Masks"
  - title: "Use gradients as a fill or stroke"
    url: "https://help.figma.com/hc/en-us/articles/34208860210199-Use-gradients-as-a-fill-or-stroke"
  - title: "Crop an image"
    url: "https://help.figma.com/hc/en-us/articles/360040675194-Crop-an-image"
---

# Mask types, layer order and alpha gradients

A mask affects siblings above it until the next mask or containing group boundary. A mask group isolates the affected layers.

- Place an image with **Cmd+Shift+K** (Windows **Ctrl+Shift+K**). In **Layers**, move the intended mask below the layers it should reveal.

- Select the mask and affected layers. Run **Use as mask** with **Control+Cmd+M** (Windows **Ctrl+Alt+M**) or Quick Actions **Cmd+K** (Windows **Ctrl+K**). Select the mask within the resulting group.

- In **Mask**, choose **Alpha** for opacity, **Vector** for the path outline or **Luminance** for brightness-based masking.

![An alpha gradient reveals content while layers outside the mask group remain opaque](./assets/alpha-mask.svg)

- For **Alpha**, set **Fill → Linear** stops to 0% and 100% opacity. Move stops to adjust the transition. Two fully opaque stops give no alpha fade even if their colors differ.

- Double-click the image to enter **Crop**. Reposition it and press **Enter**. The mask geometry remains independent.
