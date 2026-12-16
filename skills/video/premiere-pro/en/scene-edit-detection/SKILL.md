---
name: premiere-pro-scene-edit-detection
title: "Recover shot boundaries from a flattened master"
description: "Audit detected cuts with markers, preserve a continuous mix and turn a single master into gradeable shots."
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

# Recover shot boundaries from a flattened master

A rendered master contains cuts, flashes and dissolves. Flashes can produce two detections and a dissolve may produce none.

1. Right-click the master in the timeline and choose **Scene Edit Detection**. Enable only **Create clip marker at each detected cut point** and click **Analyze**.
2. Step across suspect markers with **← / →**. A single bright frame between two nearly identical frames is a likely flash. Note missed changes near dissolves.

![A flash creates two false boundaries](./assets/flash.svg)

3. For sparse cuts, target only V1 and use **Cmd+K** (Windows **Ctrl+K**) at confirmed boundaries. For dense edits, right-click **Unlink** first to keep the audio continuous.
4. Run detection again on picture with **Apply a cut at each detected cut point**. This analyzes the picture anew. Removing a marker in the first pass does not train the second pass.
5. Right-click false cuts and choose **Join Through Edits** where frames are contiguous. For a shot library, choose **Create bin of subclips from each detected cut point** during analysis.

![Choose the result of analysis](./assets/outputs.svg)
