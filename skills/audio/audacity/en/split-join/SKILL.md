---
name: audacity-split-join
title: "Splits, gaps and joins across clips"
description: "Separate clip boundaries, lift audio to another track or close a gap with rendered silence."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Split", "Split New", "Join", "Cut and leave gap", "Delete and leave gap"]
sources:
  - title: "Audacity Manual · Edit Menu: Audio Clips"
    url: "https://manual.audacityteam.org/man/edit_menu_clip_boundaries.html"
  - title: "Audacity Manual · Edit Menu: Remove Special"
    url: "https://manual.audacityteam.org/man/edit_menu_remove_special.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Splits, gaps and joins across clips

Splitting creates movable boundaries. A gap preserves the timing of everything to its right.

1. `Edit > Audio Clips > Split` **⌘I** (**Ctrl+I**) divides at the cursor or both selection edges. Each part can reveal hidden audio by trimming outward.

2. In the same submenu `Split New` moves the range to a new track at the same time, leaving a gap. **⌥⌘I** (**Ctrl+Alt+I**) requires `Full`.

3. Under `Edit > Remove Special`, `Cut and leave gap` **⌥⌘X** (**Ctrl+Alt+X**) copies the removed audio to the clipboard. Older guides call it Split Cut.

![Split Three clips · Lift middle Two clips + gap · Join One clip + silence](./assets/diagram.svg)

4. `Delete and leave gap` **⌥⌘K** (**Ctrl+Alt+K**), formerly Split Delete, preserves the clipboard. Both gap commands work with `Standard`.

5. Select into both neighbors and use `Edit > Audio Clips > Join`. **⌘J** (**Ctrl+J**) requires `Full`. Empty space becomes silence inside the joined clip.
