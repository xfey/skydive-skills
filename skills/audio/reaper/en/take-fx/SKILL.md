---
name: reaper-take-fx
title: "Take FX and item-local envelopes"
description: "Process one take, draw pitch or gain corrections and carry them with the item."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Take FX", "Take envelopes", "Pitch", "Mute"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 377"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=377"
  - title: "REAPER Videos · Take Envelopes"
    url: "https://www.reaper.fm/videos.php#hl9X3CVkdLQ"
---

# Take FX and item-local envelopes

1. Activate the take and press **⇧E** (**Shift+E**) to open its FX chain. Click `Add` and insert a processor. This chain belongs to the take and precedes the track chain.

2. Drag an FX from the browser directly onto an item for the same scope. Toggle the plug-in checkbox in the take window to compare with bypass.

3. Right-click the item and open `Take`. Toggle `Take volume envelope` or `Take pan envelope` for local level and stereo placement.

![Local automation](./assets/diagram.svg)

4. Use `Take pitch envelope` for changes in semitones and `Take mute envelope` for on/off sections. Increase track height to separate the curves visually.

5. **⇧-click** (**Shift-click**) the envelope to insert points. Put anchors on both sides of a correction and drag interior points. Right-click a point for exact values or shapes.

6. Move or copy the item to carry its take processing with it. Switching the active take calls up that take’s own FX and curves.
