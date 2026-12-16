---
name: capture-one-cull-focus
title: "Cull view, Face Focus and RAW Focus Mask"
description: "Cull uses embedded previews for speed. Evaluate fine focus in the main Viewer with the RAW file."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Cull", "Group Overview", "Face Focus", "Focus Mask"]
sources:
  - title: "Culling images"
    url: "https://support.captureone.com/hc/en-us/articles/7185822431645-Culling-images"
  - title: "The Focus Mask"
    url: "https://support.captureone.com/hc/en-us/articles/360002473597-The-Focus-Mask"
  - title: "Focus Tool (AI Snap to Eye)"
    url: "https://support.captureone.com/hc/en-us/articles/360002477058-Focus-Tool-AI-Snap-to-Eye"
  - title: "Capture One Preferences/Settings: The Focus tab"
    url: "https://support.captureone.com/hc/en-us/articles/360002487898-Capture-One-Preferences-Settings-The-Focus-tab"
  - title: "Editing keyboard shortcuts"
    url: "https://support.captureone.com/hc/en-us/articles/360002494558-Editing-keyboard-shortcuts"
---

# Cull view, Face Focus and RAW Focus Mask

Cull uses embedded previews for speed. Evaluate fine focus in the main Viewer with the RAW file.

1. Open **Import** or click **Cull** on the toolbar. In Grid, enable **Group Overview** and increase similarity to split loose groups. Only Import has checkboxes for incoming files.

2. Switch to Viewer and toggle **Face Focus** (16.2+). In Face Focus Settings choose **50%, 100%, 200%, Limit to Eye** or **Limit to Face**.

![Group Overview (Similarity ↑ · fewer per group) · Face Focus (Compare faces) · Focus Mask (Threshold ↑ · fewer edges)](./assets/controls.svg)

3. Back in the main window choose **View > Focus Mask** for RAW variants. Under **Settings > Focus** raise **Threshold** above 250 to mark fewer edges. Noise and resolution affect detection.

4. Inspect at 100% in **Refine > Focus**. In 16.3+, **Focus Area > Center to Eye** follows the nearest eye. **None** keeps the last location. To use **⌘F** (Windows **Ctrl+F**) for the overlay, check its assignment under **Edit > Edit Keyboard Shortcuts** before rebinding.
