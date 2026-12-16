---
name: logic-pro-piano-roll-brush
title: "Brush patterns, legato trims and velocity"
description: "Paint repeated MIDI figures, trim ends against following notes and preserve velocity differences."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Brush Tool", "Legato", "Velocity", "Piano Roll"]
sources:
  - title: "Apple · Logic Pro · Add notes"
    url: "https://support.apple.com/guide/logicpro/add-notes-lgcpa904cb3a/mac"
  - title: "Apple · Logic Pro · Resize notes"
    url: "https://support.apple.com/guide/logicpro/resize-notes-lgcpa90a4474/mac"
  - title: "Apple · Logic Pro · Edit note velocity"
    url: "https://support.apple.com/guide/logicpro/edit-note-velocity-lgcpa8fee137/mac"
---

# Brush patterns, legato trims and velocity

Brush spacing follows Time Quantize. The Trim commands and Velocity tool then shape articulation without changing the pattern’s pulse.

1. Open a MIDI region with **P**. Choose a `Time Quantize` value and drag the Brush horizontally. Tap **⇧** during the drag to hold a single pitch.

2. For a repeating figure, select notes, Control-click them with the Brush and choose `Define Brush Pattern`. Drag in an empty area to repeat the figure.

3. Enable `Snap to Scale` below `Scale Quantize` to constrain new Pencil and Brush notes to the chosen scale.

![Repeating notes and velocity](./assets/diagram.svg)

4. Select a single line. Under `Edit > Trim` use `Note End to Following Notes` with an 8-tick gap for separation or 4-tick overlap for legato transitions.

5. With the Pointer hold **⌃⌘** and drag vertically for velocity. Selections retain relative differences until a note reaches the 1–127 limit.
