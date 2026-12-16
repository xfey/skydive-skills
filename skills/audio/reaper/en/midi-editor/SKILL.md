---
name: reaper-midi-editor
title: "Piano roll, note length and key snap"
description: "Control pitch constraints and rhythmic placement independently in the MIDI editor."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Piano roll", "Key snap", "Grid", "MIDI editor"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 256"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=256"
  - title: "REAPER Videos · Snap to Key - MIDI"
    url: "https://www.reaper.fm/videos.php#dRN5NToxBlw"
---

# Piano roll, note length and key snap

1. Choose `Insert > New MIDI item`, double-click the item and select `View > Mode: piano roll`. The keyboard sets pitch vertically and the ruler shows musical time.

2. At the bottom set `Grid` for rhythmic spacing and enable the snap magnet. Select straight, triplet or swing subdivisions to change the available positions.

3. Use the note length selector to follow the grid or choose another value. An eighth note can start on a 1/16 grid without shortening it.

![Grid • C major](./assets/diagram.svg)

4. Double-click empty space to insert a note or drag to draw its duration. Drag the body to move it, either end to resize it and double-click a note to delete it.

5. Enable `Key snap`, choose a root and a scale. Try C major to constrain new notes to white keys. Existing out-of-scale notes remain in place.

6. Right-drag to select several notes. Press **⌘F2** (**Ctrl+F2**) for `Note Properties` to enter exact pitch, position, length, velocity or MIDI channel.
