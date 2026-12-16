---
name: fl-studio-newtone
title: "NewTone pitch, timing and MIDI transfer"
description: "Correct pitch centers and drift, edit transitions and send detected notes to an instrument."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["NewTone", "Pitch correction", "Audio to MIDI"]
sources:
  - title: "Image-Line · NewTone"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Newtone.htm"
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
---

# NewTone pitch, timing and MIDI transfer

1. In the Playlist (**F5**) open the Audio Clip menu > `Pitch correct sample`, or load NewTone in an effect slot and drop in a monophonic recording. Blocks represent detected notes.

2. Turn Center up to pull blocks toward the nearest semitone. Variation controls within-note drift and vibrato correction. Transition controls the glide between notes.

3. Right-click a note to snap its pitch. Drag vertically to retune it. Use Cut mode to separate a block containing two pitches before moving one portion.

![Detection → Pitch drift · Center → Corrected pitch · MIDI → Discrete notes](./assets/diagram.svg)

4. Drag a block edge to warp timing. **⌘-drag** (**Ctrl+drag**) an edge to detach it from adjacent notes where possible. Double-click in Advanced Edit for local variation and ramps.

5. Choose the receiving instrument and pattern in the Channel Rack (**F6**). Click `Send to piano roll` for MIDI notes. Use Send to Playlist for audio retaining the edited vocal sound.
