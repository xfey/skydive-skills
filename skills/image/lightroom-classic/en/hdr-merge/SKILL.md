---
name: lightroom-classic-hdr-merge
title: "HDR Photo Merge, alignment and deghosting"
description: "HDR Merge combines exposure brackets into an editable DNG while controlling motion artifacts separately from tone adjustments."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Photo Merge", "HDR", "Deghost", "Auto Align"]
sources:
  - title: "HDR photo merge in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/hdr-photo-merge.html"
  - title: "Keyboard shortcuts for Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/introduction-to-lightroom-classic/keyboard-shortcuts.html"
---

# HDR Photo Merge, alignment and deghosting

**Photo > Photo Merge > HDR** uses **Control+H** (Windows **Ctrl+H**). Select aligned views with a dark frame retaining highlights and a bright one retaining shadow detail.

1. Enable **Auto Align** for minor handheld shifts. For an immobile tripod sequence, compare with it off. **Auto Settings** (also called Auto Tone in Adobe Help) applies an editable starting tone adjustment.

2. Start **Deghost Amount** at **None**. If moving edges appear doubled or translucent, step through **Low**, **Medium** and **High** only as far as needed.

![−2 EV · 0 EV · +2 EV](./assets/controls.svg)

3. Enable **Show Deghost Overlay**. Larger marked areas rely more on individual frames and may reveal local noise. Zoom in around moving edges.

4. Select **Create Stack** and **Merge** to place the DNG above its sources. **Control+Shift+H** (Windows **Ctrl+Shift+H**) reuses merge settings without preview. HDR display output is a separate choice.
