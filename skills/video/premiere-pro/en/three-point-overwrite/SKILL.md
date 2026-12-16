---
name: premiere-pro-three-point-overwrite
title: "Backtime a three-point B-roll edit over dialogue"
description: "Patch picture only to V2 and place a source Out precisely against a sequence cue."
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

# Backtime a three-point B-roll edit over dialogue

A two-second cutaway must finish on the last word. At 25 fps the last visible frame is frame 50 of the selection.

1. Open the cutaway in **Source Monitor**. Mark **I** and **O** around 50 frames. In the timeline drag the leftmost source **V1** patch up to **V2** and turn off source **A1**.
2. Focus the sequence and clear old marks with **Option+X** (Windows **Ctrl+Shift+X**). Park on the last frame of the word and press **O** only.

![Backtime from an inclusive Out](./assets/backtime.svg)

3. Press **.** for **Overwrite**. Premiere calculates the missing sequence In. An Out at 00:00:09:24 puts the first frame at 00:00:08:00.
4. For a fixed start, clear sequence marks again and set **I** only. Use **,** for **Insert** if the following action should shift later. Check **Sync Lock** on the tracks that must move together.
5. To reopen that exact cutaway frame, target V2 and press **F**. Track targeting controls **Match Frame**, while the source patches control incoming picture and sound.

![Overwrite or insert at the same cue](./assets/patch.svg)
