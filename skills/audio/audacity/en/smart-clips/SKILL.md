---
name: audacity-smart-clips
title: "Smart Clips and recoverable cut lines"
description: "Recover hidden edges, shift several clips together or reopen a saved cut."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Audio Clips", "Trim Audio", "Enable cut lines"]
sources:
  - title: "Audacity Manual · Audio Clips"
    url: "https://manual.audacityteam.org/man/audacity_tracks_and_clips.html"
  - title: "Audacity Manual · Preferences settings that affect Edit behavior"
    url: "https://manual.audacityteam.org/man/preferences_settings_that_affect_edit_behavior.html"
  - title: "Audacity Manual · Tracks Behaviors Preferences"
    url: "https://manual.audacityteam.org/man/tracks_behaviors_preferences.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Smart Clips and recoverable cut lines

A trim changes which samples play. A move shifts the visible window and its hidden material together.

1. Drag an upper corner inward with the trim cursor. Pull it back out into free space to reveal the original samples. Hidden tails are excluded from export.

2. Drag the clip’s top bar to move it in time or into an available gap on another track. To simulate a slip within fixed bounds, move the clip then retrim both ends to the original times.

3. Select across several clips and drag a header **inside** that range. Grabbing outside moves just the grabbed clip.

![Trim handles Hidden ends · Move header Same span, later · Cut Click red line to restore](./assets/diagram.svg)

4. For recoverable internal cuts, enable `Tracks Behaviors > Enable cut lines` in `Preferences` (**⌘,** or **Ctrl+P**). Use `Edit > Cut` **⌘X** (**Ctrl+X**) strictly inside a clip.

5. Click the red line to restore audio, even after reopening the project. Right-click removes the marker without restoring. A cut touching a clip edge leaves no line.
