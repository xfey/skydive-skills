---
name: davinci-resolve-replace-fit-to-fill
title: "Replace and Fit to Fill edit point alignment"
description: "Align two playheads at normal speed or retime a marked source range to fit fixed timeline boundaries."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Replace", "Fit to Fill", "three-point edit", "four-point edit"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 836–840"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=836"
---

# Replace and Fit to Fill edit point alignment

Both operations preserve downstream edit positions. Replace aligns a chosen source frame to timeline time. Fit to Fill matches both ends by changing speed.

1. On Edit (**Shift+4**), load the source into the source viewer. Enable only the required video and audio destination tracks. **Option+X** (Windows **Alt+X**) clears In and Out in the focused viewer.

2. For `Replace`, clear both viewers’ marks. Park the source on the sync frame and the timeline on its destination inside a clip. Press **F11** to replace that event.

3. Resolve needs source frames on both sides of the sync frame to cover the target. Mark a shorter timeline interval with **I** and **O** to limit replacement.

![Playhead alignment and duration matching with a 150% speed example](./assets/diagram.svg)

4. For a four-point edit mark In and Out in both viewers. Choose `Edit > Fit to Fill` or press **Shift+F11**. The selected source span fills the marked timeline duration.

5. **Rate = source duration ÷ target duration × 100%**. A three-second selection in a two-second range plays at **150%**. Use durations in seconds for mixed frame rates.
