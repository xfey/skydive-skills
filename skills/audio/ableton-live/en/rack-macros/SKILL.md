---
name: ableton-live-rack-macros
title: "Macro ranges, variations and randomization"
description: "Map several controls to one knob, reverse selected responses and recall or randomize snapshots."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Macro Controls", "Macro Variations", "Randomization"]
sources:
  - title: "Ableton · Live 12 · Instrument, Drum and Effect Racks"
    url: "https://www.ableton.com/en/live-manual/12/instrument-drum-and-effect-racks/#using-the-macro-controls"
---

# Macro ranges, variations and randomization

A rack exposes up to **16** Macros. Each mapped parameter has its own range even when several share a Macro.

1. Show Macro Controls, enter `Map`, click a device parameter and then click `Map` below its destination knob. Repeat to add targets.

2. Set `Min` and `Max` in the Mapping Browser. Make Min greater than Max to invert one response. Exit Map to use the knob.

3. Open Macro Variations and click `New` to store current values. The triangle recalls a variation. The camera overwrites it with current values.

![One Macro, multiple destinations](./assets/diagram.svg)

4. Click `Rand` to randomize eligible Macros. Right-click a knob and choose `Exclude Macro from Randomization` to hold its value.

5. Exclusion from variations is separate. Use the Macro’s context menu to let a live performance control survive snapshot recalls.
