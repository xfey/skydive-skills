---
name: indesign-frame-fitting
title: "Proportional fitting, cropping and Auto-Fit"
description: "Scale the image, the frame or both and control which part of a placed graphic stays visible."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Frame Fitting Options", "Content-Aware Fit", "Auto-Fit", "Fill Frame Proportionally"]
sources:
  - title: "Fit an object to its frame"
    url: "https://helpx.adobe.com/indesign/desktop/add-graphics-and-media/manage-frames-and-objects/fit-object-to-frame.html"
  - title: "Keyboard shortcuts"
    url: "https://helpx.adobe.com/indesign/using/default-keyboard-shortcuts.html"
  - title: "Move a frame or its content"
    url: "https://helpx.adobe.com/indesign/desktop/add-graphics-and-media/manage-frames-and-objects/move-frame-content.html"
---

# Proportional fitting, cropping and Auto-Fit

A graphic frame is a crop window over independent content. The two rectangles can have different proportions.

1. **Fit.** Select the frame and open `Object > Fitting`. **Fit Content Proportionally** uses the smaller of frame width ÷ image width and frame height ÷ image height. The entire image fits, possibly with gaps.

2. **Fill.** **Fill Frame Proportionally** uses the larger ratio and crops the excess. Content-Aware Fit chooses a crop around prominent features. Fit Frame to Content changes the frame, while Fit Content to Frame can distort the image.

![Fit Content Proportionally · Whole image · gaps above and below · Fill Frame Proportionally · Frame covered · sides cropped](./assets/frame-fitting.svg)

3. **Resize.** With Auto-Fit off, drag a frame handle with Selection to change the crop. Drag the content grabber to pan the image inside. `⌘⇧`‑drag (`Ctrl+Shift`‑drag) a frame corner to scale both proportionally.

4. **Automatic.** Under `Object > Fitting > Frame Fitting Options`, select the fit method and Align From point. Enable Auto-Fit to reapply fitting when the frame changes size.
