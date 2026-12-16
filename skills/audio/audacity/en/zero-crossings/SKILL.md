---
name: audacity-zero-crossings
title: "Zero crossings at edit boundaries"
description: "Align a cursor or both selection edges with low-amplitude rising crossings to reduce clicks."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["At Zero Crossings", "Waveform", "Split"]
sources:
  - title: "Audacity Manual · Select Menu"
    url: "https://manual.audacityteam.org/man/select_menu.html"
  - title: "Audacity Manual · Audio Clips"
    url: "https://manual.audacityteam.org/man/audacity_tracks_and_clips.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Zero crossings at edit boundaries

An abrupt jump between sample values creates a click. Matching values and slope across the splice reduces that jump.

1. In `Waveform`, zoom into the proposed cut. For a single split click once. To remove a span drag across it.

2. Press **Z** for `Select > At Zero Crossings` before cutting. Both ends of a range can move, so its length can change by a few samples.

3. Look for a rising crossing from negative to positive. The search favors low surrounding amplitude and can skip a nearer crossing.

![Discontinuity Large jump · Rising crossing At Zero Crossings · Z · Matched splice Similar slopes](./assets/diagram.svg)

4. In stereo the two channels share the boundary. If one channel still jumps, use a short overlap and crossfade across the splice.

5. If the search intersects stretched audio, select the clip and use `Edit > Audio Clips > Render Pitch and Speed` first. Press **⌘I** (**Ctrl+I**) at the adjusted cursor to split.
