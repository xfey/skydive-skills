---
name: gimp-layer-masks
title: "Layer mask initialization, editing and application"
description: "Choose a mask source, identify the active thumbnail and separate applying from deleting."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Add Layer Masks", "Edit Layer Mask", "Apply Layer Masks", "Alpha", "Layers"]
sources:
  - title: "GIMP 3.0 — Add Layer Masks"
    url: "https://docs.gimp.org/3.0/en/gimp-layer-mask-add.html"
  - title: "GIMP 3.0 — The “Mask” Submenu"
    url: "https://docs.gimp.org/3.0/en/gimp-layer-mask-menu.html"
---

# Layer mask initialization, editing and application

Mask white reveals and black conceals. A 50% mask over a 50% opaque pixel yields 25% coverage before layer opacity.

`Layer > Mask > Add Layer Masks`

1. Choose white to start visible, black to start hidden, or **Selection** to capture the current selection. A saved channel can also initialize the mask.
2. Transfer alpha to the mask to move existing transparency into editable grayscale. Copying alpha while retaining it can attenuate edges twice.
3. Select the mask thumbnail and clear residual selections. Paint black or white. Click the image thumbnail before changing color pixels.

![Grayscale · Mask thumbnail · Coverage](./assets/diagram.svg)

4. Use `Layer > Mask > Show Layer Masks` to inspect grayscale and `Layer > Mask > Disable Layer Masks` to bypass the result temporarily.
5. Apply commits the mask into alpha. Delete removes the mask and reveals the underlying unmasked pixels.
