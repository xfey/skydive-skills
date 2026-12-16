---
name: ableton-live-remote-mapping
title: "Key and MIDI mapping ranges"
description: "Assign keys, notes and continuous controllers and invert individual parameter ranges."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Key Map Mode", "MIDI Map Mode", "Mapping Browser"]
sources:
  - title: "Ableton · Live 12 · MIDI and Key Remote Control"
    url: "https://www.ableton.com/en/live-manual/12/midi-and-key-remote-control/"
  - title: "Ableton · Live 12 · Live Keyboard Shortcuts"
    url: "https://www.ableton.com/en/live-manual/12/live-keyboard-shortcuts/"
---

# Key and MIDI mapping ranges

The Mapping Browser lists assignments for the active mapping mode. A single key can switch a continuous parameter between two limits.

1. Enter `Key Map Mode` with **⌘K** (**Ctrl+K**). Click a highlighted control, press a key, then repeat the shortcut to exit.

2. For hardware, enable `Remote` on the input under `Settings > Link, Tempo & MIDI > MIDI Ports`. Enable the output for supported feedback.

3. Press **⌘M** (**Ctrl+M**), click a target and move a controller or play a note. A mapped note is reserved for remote control.

![Controller input increases to the right](./assets/diagram.svg)

4. Set `Min` and `Max` on each row. Right-click the range to invert it, making a rising controller value lower the target.

5. Select an assignment and press **Delete** (**Backspace**) to release it. Exit MIDI mapping with the same shortcut before playing.
