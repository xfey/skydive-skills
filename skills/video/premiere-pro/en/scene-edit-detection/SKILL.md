---
name: premiere-pro-scene-edit-detection
title: "Scene Edit Detection: Clip Markers, Cuts and Subclips"
description: "Turn detected shot boundaries into review markers, timeline edits or a bin of reusable source ranges."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["scene edit detection", "master", "subclips", "markers"]
sources:
  - title: "Detect edit points using Scene Edit Detection in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/change-clip-sequence/detect-edit-points-using-scene-edit-detection.html"
  - title: "Premiere keyboard shortcuts | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# Scene Edit Detection: Clip Markers, Cuts and Subclips

Detection analyzes picture changes within a timeline clip. The selected output options determine whether the timeline is split.

1. Right-click a timeline clip > **Scene Edit Detection**. Enable only **Create clip marker at each detected cut point** and click **Analyze** for a non-cutting pass.

2. Step across suspect markers with **← / →**. A single bright frame between two nearly identical frames is a likely flash. Note missed changes near dissolves.

![A flash creates two false boundaries](./assets/flash.svg)

3. To cut manually, target only the video track and press **Cmd+K** (Windows **Ctrl+K**) at accepted points. For automatic picture-only cuts, right-click **Unlink** before analysis.

4. Run detection again on picture with **Apply a cut at each detected cut point**. This analyzes the picture anew. Removing a marker in the first pass does not train the second pass.

5. Right-click false cuts and choose **Join Through Edits** where frames are contiguous. For a shot library, choose **Create bin of subclips from each detected cut point** during analysis.

![Choose the result of analysis](./assets/outputs.svg)
