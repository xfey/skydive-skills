---
name: davinci-resolve-elastic-wave-retiming
title: "Elastic Wave pitch-preserving audio retiming"
description: "Anchor audio at two boundaries and shift a transient between them while maintaining pitch."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Elastic Wave", "time points", "Voice", "General Purpose"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3923–3926"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3923"
---

# Elastic Wave pitch-preserving audio retiming

Elastic Wave changes the duration between adjacent timing points. Moving a point stretches one interval while compressing its neighbor.

1. On Fairlight (**Shift+7**), right-click the audio clip → `Elastic Wave`. Choose `Voice` for speech or singing and `General Purpose` for music or effects.

2. **Cmd-click** (Windows **Ctrl-click**) the waveform before and after the section to anchor it. Add a third point on the transient to move.

3. Drag the middle point right to slow the left interval and speed up the right. Drag left to reverse the relationship. Audio beyond both anchors stays aligned.

![A rightward move stretches the left interval and shortens the right](./assets/diagram.svg)

4. For **200 ms** stretched to **250 ms**, playback speed is **200 ÷ 250 = 80%**. Add space between anchors to distribute a large timing correction.

5. Right-click a point → `Remove Speed Keyframe` to remove one change. Right-click the clip → `Reset Speed Curve` to clear all. Closing the overlay keeps the retime.
