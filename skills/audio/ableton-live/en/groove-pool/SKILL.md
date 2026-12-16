---
name: ableton-live-groove-pool
title: "Groove Pool timing and Commit Groove"
description: "Balance straight quantization, timing offsets and velocity before writing groove changes to a clip."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Groove Pool", "Timing", "Commit Groove"]
sources:
  - title: "Ableton · Live 12 · Using Grooves"
    url: "https://www.ableton.com/en/live-manual/12/using-grooves/"
---

# Groove Pool timing and Commit Groove

Drag an `.agr` file from the browser onto MIDI or warped audio. All clips using that groove share its pool settings.

1. Open `Groove Pool` with **⌥⌘6** (**Ctrl+Alt+6**). Set `Base` to the subdivision from which the groove’s offsets are measured.

2. `Quantize` straightens notes before groove application. **100%** snaps to Base. `Timing` then scales displacement toward the groove.

3. `Random` scatters notes independently, even inside chords. `Velocity` spans **−100 to +100**. Negative values reverse accents.

![Groove timing stages](./assets/diagram.svg)

4. `Global Amount` scales Timing, Random and Velocity across the pool up to **130%**. The initial Quantize stage remains separate.

5. Click `Commit Groove` above the clip chooser. MIDI notes move or audio Warp Markers are created. The clip’s groove resets to `None`.
