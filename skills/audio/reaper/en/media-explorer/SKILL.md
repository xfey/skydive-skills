---
name: reaper-media-explorer
title: "Media Explorer preview, databases and sampler insertion"
description: "Search across folders, audition loops at project tempo and send a selection to the sampler."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Media Explorer", "Tempo match", "Database", "ReaSamplOmatic5000"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 89"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=89"
  - title: "REAPER Videos · The Media Explorer"
    url: "https://www.reaper.fm/videos.php#G003L7RrZVE"
---

# Media Explorer preview, databases and sampler insertion

1. Open `View > Media Explorer` **⌥⌘X** (**Ctrl+Alt+X**). Right-click empty space in the shortcuts pane, choose `Create new database…` and name it.

2. Drag files or folders onto the database. It indexes their paths. Select it and enter terms such as `kick NOT loop` in the search field to narrow results.

3. Select a file, start preview and drag on its waveform to audition a range. Enable `Tempo match` and try half or double when the beat interpretation is off by a factor of two.

![From disk to instrument](./assets/diagram.svg)

4. Adjust `Pitch` in semitones and `Rate` for speed. `Preserve pitch when tempo-matching or changing play rate` keeps speed adjustments from transposing the sound.

5. For an arrange item check `Apply preview pitch/rate to inserted media item` and drag the preview range to a track. The option determines whether those adjustments carry over.

6. For MIDI triggering right-click the file and choose `Insert into sample player > Insert sample player on a new track` to load `ReaSamplOmatic5000`. `Reuse active sample player` targets the current instance.
