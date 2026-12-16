---
name: ableton-live-warp-markers
title: "Warp Markers, segment tempo and Lead/Follow"
description: "Align downbeats, correct BPM estimates and derive Set tempo from an Arrangement clip."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Warp Markers", "BPM", "Lead/Follow"]
sources:
  - title: "Ableton · Live 12 · Audio Clips, Tempo, and Warping"
    url: "https://www.ableton.com/en/live-manual/12/audio-clips-tempo-and-warping/"
---

# Warp Markers, segment tempo and Lead/Follow

A Warp Marker pins a sample position to a beat. The distance between successive anchors defines the local stretch.

1. Enable `Warp` in Clip View. Right-click the first downbeat in the Sample Editor and choose `Set 1.1.1 Here`.

2. Check the source tempo in `Audio Utilities > BPM` (Seg. BPM in older layouts). Correct half or double estimates with `×2` or `÷2`.

3. Double-click a gray pseudo-marker to anchor it. **⌘-double-click** (**Ctrl+double-click**) also pins the neighboring transients. Drag the middle marker onto the grid.

![Beat anchors and tempo](./assets/diagram.svg)

4. In Arrangement switch `Follow` (tempo follower) to `Lead` (tempo leader). The clip runs at its original speed and drives Main tempo automation. The lowest playing leader wins.

5. Right-click tempo and choose `Unfollow Tempo Automation` to retain an editable tempo curve and switch all leaders back to followers.
