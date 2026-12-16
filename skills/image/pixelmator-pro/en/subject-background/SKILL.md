---
name: pixelmator-pro-subject-background
title: "Select Subject, Remove Background and Hide Background"
description: "Choose between a selection, erased pixels and an editable mask."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Select Subject", "Remove Background", "mask"]
sources:
  - title: "Make intelligent selections in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pixefcaa405e/mac"
  - title: "Remove or hide an image background in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-ca/guide/pixelmator-pro/pix9c48d501c/mac"
  - title: "Add and edit bitmap masks in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pix9feaf6a04/mac"
  - title: "Keyboard shortcuts and gestures in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix71a3304c4/mac"
---

# Select Subject, Remove Background and Hide Background

1. On the target layer choose `Edit > Select Subject` (⌃S). Only the selection outline changes. The pixels are still intact.

2. For a composite, activate a selection tool and ⌥-click **Select Subject** in its pane to consider all layers.

3. Use `Edit > Select and Mask` (⌥⌘R) to correct the boundary before output. Choose **Mask** to keep the selected area visible.

![Selection / Deleted pixels / Layer mask](./assets/diagram.svg)

4. For direct removal on an image layer click **Remove Background** in the toolbar (⇧Delete). This deletes the detected background, including any misidentified details.

5. ⌥-click **Remove Background** or use the Layers sidebar’s **Mask > Hide Background** to keep those pixels. Paint white on the mask to restore missing detail.

6. On a group, ordinary removal creates a mask too. For independent boundaries run the command on individual layers inside the group.
