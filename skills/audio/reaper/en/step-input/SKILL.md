---
name: reaper-step-input
title: "Step recording with MIDI or function keys"
description: "Enter pitches at the edit cursor and control the increment without real-time recording."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Step input", "F1-F12", "Note length"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 263"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=263"
  - title: "REAPER Videos · Step Recording MIDI Keys"
    url: "https://www.reaper.fm/videos.php#gUMc243NxSM"
---

# Step recording with MIDI or function keys

1. Insert a MIDI item and double-click it. Place the edit cursor inside the item and leave the transport stopped.

2. In the MIDI editor choose `Options > Use all MIDI inputs for step recording`. With a connected MIDI keyboard, play a note to insert it at the cursor.

3. Set the grid and note length near the transport. Set both to 1/8 for adjacent eighth notes. The insertion point advances as notes are entered.

![Step by eighths](./assets/diagram.svg)

4. For computer keys choose `Options > Use F1-F12 for step recording`. On keyboards with media keys, hold **Fn** if needed.

5. Click C on the piano keyboard to map **F1** to that C. **F2** then enters C♯ and **F3** enters D. Click a new root to shift the whole row.

6. Reposition the cursor to leave a rest or change the grid for a new step size. Disable the same option when finished to release the keys.
