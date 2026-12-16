---
name: audition-zero-crossings
title: "Zero crossings and snap targets"
description: "Place sample edits near zero amplitude and switch between marker, ruler and frame grids."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Zero Crossings", "Snapping", "Time Selection"]
sources:
  - title: "Selecting audio & audio ranges in Adobe audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/selecting-audio.html"
  - title: "Using Audition to view, zoom, and navigate audio | Audition"
    url: "https://helpx.adobe.com/audition/desktop/workspace-and-setup/viewing-zooming-navigating-audio.html"
  - title: "Learn and understand the default keyboard shortcuts | Audition"
    url: "https://helpx.adobe.com/audition/desktop/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# Zero crossings and snap targets

A cut through a high sample can introduce a step. Matching both level and slope reduces the discontinuity.

1. In **Waveform**, drag with **Time Selection**. Use **=** and **−** to zoom horizontally and drag an edge to refine the interval.

2. Choose `Edit > Zero Crossings > Adjust Selection Inward`. Both edges move to crossings inside the original span, shortening it.

![Off zero · Level discontinuity · Inward · Nearest inner crossing · Snap to frames · Video grid](./assets/diagram.svg)

3. For ongoing edits, enable **Toggle Snapping** above the editor and check `Edit > Snapping > Snap To Zero Crossings`.

4. Choose **Snap To Markers** for cue positions. Only one ruler setting can be active. **Fine** follows the visible subdivisions as you zoom.

5. For picture sync use an SMPTE time display and **Snap To Frames**. A short fade can smooth a join when a frame misses the crossing.
