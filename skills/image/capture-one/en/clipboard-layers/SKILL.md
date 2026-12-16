---
name: capture-one-clipboard-layers
title: "Selective Adjustments Clipboard and layer transfer"
description: "The global clipboard can copy a mix of tool settings and individual layers. The double arrow on a tool limits the transfer to that tool."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Adjustments Clipboard", "Autoselect", "Copy Adjustments", "Apply Adjustments"]
sources:
  - title: "Copy and Apply adjustments and layers"
    url: "https://support.captureone.com/hc/en-us/articles/360002401957-Copy-and-Apply-adjustments-and-layers"
  - title: "Adjustments Clipboard Tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002485038-Adjustments-Clipboard-Tool"
  - title: "AI Masking"
    url: "https://support.captureone.com/hc/en-us/articles/14055231933853-AI-Masking"
---

# Selective Adjustments Clipboard and layer transfer

The global clipboard can copy a mix of tool settings and individual layers. The double arrow on a tool limits the transfer to that tool.

1. Under **Adjustments Clipboard > … > Autoselect**, choose **Adjusted**, **Adjusted except Composition** to omit crop, rotation and keystone, or **None** for manual selection.

2. Select the source and press **⇧⌘C** (Windows **Ctrl+Shift+C**). Expand **Layers**, check only the layers to transfer and clear unrelated checkboxes, including global Exposure if necessary.

![Primary (Copy adjustments) · Clipboard (Check layers) · Apply (Selected targets)](./assets/controls.svg)

3. Select targets, turn on **Image > Edit All Selected**, then press **⇧⌘V** (Windows **Ctrl+Shift+V**). AI masks recalculate per image. Drawn masks require matching placement.

4. Layers normally append above existing ones. With name conflicts in 16.7.3+, choose **Skip**, **Add as duplicates** or **Replace** according to whether both versions should survive.
