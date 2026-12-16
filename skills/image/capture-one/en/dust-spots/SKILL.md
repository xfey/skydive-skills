---
name: capture-one-dust-spots
title: "Automatic dust detection and manual spot repair"
description: "Since 16.2, Dust Removal combines automatic detection with two separate manual cursors. Older builds call the shared tool Spot Removal."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Dust Removal", "Remove Dust", "Remove Spot", "Spot Removal"]
sources:
  - title: "Dust Removal"
    url: "https://support.captureone.com/hc/en-us/articles/10913734650653-Dust-Removal"
  - title: "Removing spots and sensor dust"
    url: "https://support.captureone.com/hc/en-us/articles/360002616618-Removing-spots-and-sensor-dust"
  - title: "Removing sensor dust from multiple images"
    url: "https://support.captureone.com/hc/en-us/articles/360002616658-Removing-sensor-dust-from-multiple-images"
---

# Automatic dust detection and manual spot repair

Since 16.2, Dust Removal combines automatic detection with two separate manual cursors. Older builds call the shared tool Spot Removal.

1. Open **Refine > Dust Removal** and click **Remove Dust** or press **⌥O** (Windows **Alt+O**). Run it on individual RAW variants or a selection for per-frame detection.

2. Select the **Remove Dust** cursor from the **O** group to see marked circles. Use it for diffuse sensor dust and **Remove Spot** for distinct small blemishes.

![Detect (RAW analysis) · Resize (Bracket keys) · Repair (Inspect boundaries)](./assets/controls.svg)

3. Use **[** and **]** to fit the circle to the mark. Click to add a repair or drag to set its size. Select a false detection and press Backspace to remove the correction.

4. Copy fixed dust positions only between matching sensor frames. For irregular marks across edges, use a **Heal** layer and move its source point.
