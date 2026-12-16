---
name: fl-studio-clip-fades
title: "Clip gain, fades and crossfades"
description: "Set instance gain in dB, curve a fade and link overlapping fade handles."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Clip gain", "Fade handles", "Automatic crossfades"]
sources:
  - title: "Image-Line · Audio Clips - Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist_audioclip.htm"
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
---

# Clip gain, fades and crossfades

1. In the Playlist (**F5**) enable Show fades (**⇧F**, FL Studio 21+). Drag the bottom semicircle vertically from silence up to +36 dB. **⌥-click** (**Alt+click**) resets gain.

2. Drag the top triangles horizontally for fade duration. Press **⌥** (**Alt**) after grabbing to bypass snap. Holding the modifier before clicking resets the handle.

3. Drag a round tension handle vertically to change curvature. Right-click it for Single or Smooth. Enable `View > Show fade previews` to see the resulting waveform.

![Clip gain → Lower handle · Fade length → Upper triangles · Crossfade → Overlap](./assets/diagram.svg)

4. Right-click Show fades and enable `Automatic crossfades` for this project. Overlap two Audio Clips on one row. Overlap width determines the transition time.

5. Equal tension values link overlapping curves. If manual fades prevent an automatic transition, select both clips and choose `Clip menu > Reset fades` to discard the manual shapes.
