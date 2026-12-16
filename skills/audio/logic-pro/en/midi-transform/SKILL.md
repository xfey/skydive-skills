---
name: logic-pro-midi-transform
title: "MIDI Transform conditions and preset operations"
description: "Humanize note events, cap velocities or scale both event positions and lengths for half or double speed."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["MIDI Transform", "Humanize", "Velocity Limiter", "Double Speed"]
sources:
  - title: "Apple · Logic Pro · Use MIDI transform sets"
    url: "https://support.apple.com/guide/logicpro/use-midi-transform-sets-lgcp215821c0/mac"
  - title: "Apple · Logic Pro · MIDI Transform window presets"
    url: "https://support.apple.com/guide/logicpro/midi-transform-window-presets-lgcp215831be/mac"
---

# MIDI Transform conditions and preset operations

Transform writes event changes. Applying a speed or randomization preset twice compounds the result.

1. Select MIDI events and press **⌘9** (`Window > Open MIDI Transform`), or choose a preset under `Functions > MIDI Transform` in the Piano Roll.

2. The upper conditions filter events, such as `Status = Note`. `Select Only` previews matches. `Select and Operate` processes matches. `Operate Only` ignores conditions and edits the current selection.

3. `Humanize` randomizes Position, Velocity and Length separately. Set Position variation to zero when only dynamics and duration should vary.

![Scaling position and length](./assets/diagram.svg)

4. `Fixed Velocity` assigns one value to every selected note. `Velocity Limiter` caps only the upper end, preserving quieter notes.

5. `Double Speed` divides Position and Length by 2. `Half Speed` multiplies both by 2. Extend the region boundary to expose events moved beyond its end.
