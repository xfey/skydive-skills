---
name: audacity-multi-view
title: "Multi-view layout and linked selections"
description: "Stack waveform and spectrogram views of one track, swap their order and retain frequency bounds while moving in time."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Multi-view", "Spectrogram", "Waveform"]
sources:
  - title: "Audacity Manual · Multi-view"
    url: "https://manual.audacityteam.org/man/multi_view.html"
  - title: "Audacity Manual · Spectrogram View"
    url: "https://manual.audacityteam.org/man/spectrogram_view.html"
  - title: "Audacity Manual · Spectral Selection and Editing"
    url: "https://manual.audacityteam.org/man/spectral_selection.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Multi-view layout and linked selections

The two views share one audio track. The divider changes screen space without duplicating or mixing samples.

1. Open the track panel’s three-dot menu. Choose `Waveform` or `Spectrogram` first, then enable `Multi-view`. The original view stays on top.

2. Drag the divider at the double triangles to resize. Press Esc before releasing to cancel. Pull inward from the track edge to reopen a collapsed view.

3. Near the divider’s far left, wait for the hand cursor and drag vertically to swap the views. Each vertical ruler still controls its own scale.

![Multi-view 50 / 50 · Shared time range Both panels · Retained bandwidth New time range](./assets/diagram.svg)

4. Draw a spectral box. Its time span appears on the waveform. Drag there to reuse the band at a new time. `Toggle Spectral Selection` (**Q**, `Full` only) switches between that band and all frequencies.

5. Disable `Multi-view` to retain the upper view. For fine envelope work leave `Waveform` on top so the divider cannot intercept handle drags.
