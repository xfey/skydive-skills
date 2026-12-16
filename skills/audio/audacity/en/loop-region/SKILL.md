---
name: audacity-loop-region
title: "Loop regions and independent selections"
description: "Set a repeat range from the waveform and move its boundaries without disturbing the edit selection."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Looping", "Set Loop to Selection", "Clear Loop"]
sources:
  - title: "Audacity Manual · Timeline"
    url: "https://manual.audacityteam.org/man/timeline.html"
  - title: "Audacity Manual · Transport Menu"
    url: "https://manual.audacityteam.org/man/transport_menu.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Loop regions and independent selections

A timeline loop controls playback. Effects still use the highlighted audio below it.

1. Drag across the timeline to create a loop, then press **Space** to play. Drag either end to resize or the middle to shift it.

2. For exact boundaries select audio first and press **⇧L** (**Shift+L**) for `Transport > Looping > Set Loop to Selection`.

3. Right-click the ruler. Leave `Setting a loop region also makes an audio selection` off to audition a wider context around a short edit.

![Loop span 2–8 s · Edit selection 4–6 s · Linked bounds 2–8 s](./assets/diagram.svg)

4. Enable that option to move both ranges together while refining the repeat points. The waveform highlight now follows the ruler drag.

5. **L** toggles looping and retains the bounds. `Clear Loop` **⌥⇧L** (**Shift+Alt+L**) removes the range.
