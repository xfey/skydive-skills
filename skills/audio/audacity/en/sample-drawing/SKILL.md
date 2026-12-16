---
name: audacity-sample-drawing
title: "Multi-Tool switching and sample drawing"
description: "Switch by pointer position and redraw spikes at sample resolution with modifier keys."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Draw Tool", "Multi-Tool", "Waveform"]
sources:
  - title: "Audacity Manual · Multi-Tool"
    url: "https://manual.audacityteam.org/man/multi_tool.html"
  - title: "Audacity Manual · Draw Tool"
    url: "https://manual.audacityteam.org/man/draw_tool.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Multi-Tool switching and sample drawing

Sample drawing changes waveform values directly. It works at a zoom level where individual dots are visible.

1. Press **F6** for `Multi-Tool`. Drag in open waveform space to select, near the envelope boundary to change gain or near visible sample lines to draw.

2. For a fixed pencil choose `Draw Tool` **F3**. Use `Waveform` in the track menu and zoom horizontally until dots separate.

3. Drag through the spike from a good sample on one side toward the other. Follow the local slope to avoid another sharp corner.

![Sample spike F3 · Single point Cmd / Ctrl · Smoothed contour Follow the slope](./assets/diagram.svg)

4. Hold **⌘** (**Ctrl**) before pressing to constrain the move to one sample even if the pointer slips sideways.

5. Brush across a cluster with **⌥** (Windows **Alt**, Linux **Ctrl+Alt**) to smooth local differences. **F1** returns to `Selection Tool`.
