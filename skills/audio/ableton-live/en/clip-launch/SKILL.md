---
name: ableton-live-clip-launch
title: "Clip launch modes, quantization and Legato"
description: "Control press and release behavior, retrigger intervals and playback position at clip changes."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Launch Modes", "Legato", "Quantization"]
sources:
  - title: "Ableton · Live 12 · Launching Clips"
    url: "https://www.ableton.com/en/live-manual/12/launching-clips/"
  - title: "Ableton · Live 12 · Live Keyboard Shortcuts"
    url: "https://www.ableton.com/en/live-manual/12/live-keyboard-shortcuts/"
---

# Clip launch modes, quantization and Legato

Double-click a Session clip and open the clip panel with the launch icon. Multi-select clips first to edit their launch settings together.

1. `Trigger` launches on press and ignores release. `Gate` starts on press and stops on release.

2. `Toggle` alternates start and stop on successive presses. `Repeat` retriggers at the clip quantization rate while held.

3. Choose `None` for immediate launch, a division for a local grid or `Global` to inherit the Control Bar setting.

![Held input and clip position](./assets/diagram.svg)

4. **⌘6/7/8/9/0** (**Ctrl+6/7/8/9/0**) sets global quantization to 1/16, 1/8, 1/4, one bar or off respectively.

5. Enable `Legato` on the incoming clip to inherit the playing clip’s beat position on that track, even with quantization off.
