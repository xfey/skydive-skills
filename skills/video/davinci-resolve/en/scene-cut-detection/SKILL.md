---
name: davinci-resolve-scene-cut-detection
title: "Scene Cut Detection threshold and cut list pruning"
description: "Split flattened media by confidence peaks and correct false or missed edits before import."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Scene Cut Detection", "Media Storage", "Prune", "Detect Scene Cuts"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 457–464"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=457"
---

# Scene Cut Detection threshold and cut list pruning

Media’s Scene Detect window builds source ranges before import. Studio also offers detection directly on an edited timeline.

1. On Media (**Shift+2**), right-click a file in `Media Storage` → `Scene Cut Detection`. Click `Auto Scene Detect`. Each vertical line represents a candidate edit.

2. Raise the horizontal confidence threshold to exclude weaker peaks. Lower it to recover subtle cuts. Fast movement can also produce high peaks.

3. Select a candidate in the Cut List. For a hard cut, the left viewer shows the outgoing frame, while center and right should show two similar incoming frames.

![Confidence peaks above the dashed line enter the cut list](./assets/diagram.svg)

4. Mark a cluster around a dissolve with **I** and **O** and click `Prune`. Use Delete on remaining false detections or Add on the first frame after a missed cut.

5. `Add Cuts to Media Pool` imports ranges referencing the same file. For a Studio timeline selection use `Timeline > Detect Scene Cuts` to split the existing item.
