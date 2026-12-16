---
name: premiere-pro-three-point-overwrite
title: "Three-Point Editing: Backtiming, Overwrite and Insert"
description: "Set three source and sequence marks to derive the fourth from duration and inclusive frame boundaries."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["three-point edit", "source patching", "overwrite", "backtime", "insert"]
sources:
  - title: "Add media to timeline using Source Patching in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/intro-to-editing/add-media-to-the-timeline-using-source-patching.html"
  - title: "Use track targeting in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/intro-to-editing/work-with-clips-on-the-timeline-using-track-targeting.html"
  - title: "Premiere keyboard shortcuts | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html"
  - title: "Premiere2026系统教程-我要自学网"
    url: "https://www.51zxw.net/List.aspx?cid=1583"
  - title: "Premiere进阶视频教程-我要自学网"
    url: "https://www.51zxw.net/List.aspx?cid=362"
---

# Three-Point Editing: Backtiming, Overwrite and Insert

Set both marks in one monitor and a single mark in the other. The paired marks define duration. The single mark fixes the start or finish.

1. In **Source Monitor** mark **I** and **O**. Use the leftmost timeline patches to route components. For video only, drag source **V1** to the destination video track and disable audio patches.

2. Focus the timeline. Clear old marks with **Option+X** (Windows **Ctrl+Shift+X**) and press **O** on the last frame to be replaced.

![Backtime from an inclusive Out](./assets/backtime.svg)

3. Press **.** for **Overwrite**. Sequence In = Out − frame count + 1. At 25 fps, 50 frames ending at 00:00:09:24 start at 00:00:08:00.

4. For a fixed start, clear sequence marks again and set **I** only. Use **,** for **Insert** if the following action should shift later. Check **Sync Lock** on the tracks that must move together.

5. To fill a marked sequence range, set both sequence marks and only the source In or Out. Clear any fourth mark to avoid a duration conflict.

![Overwrite or insert at the same cue](./assets/patch.svg)
