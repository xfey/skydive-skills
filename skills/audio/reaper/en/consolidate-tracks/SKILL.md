---
name: reaper-consolidate-tracks
title: "Consolidate tracks for time-aligned interchange"
description: "Create aligned audio files from fragmented edits while leaving track mix processing out."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Consolidate/Export tracks", "WAV", "Time selection"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 414"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=414"
  - title: "REAPER Videos · Consolidate & Export Tracks"
    url: "https://www.reaper.fm/videos.php#KClN0Pl-PWs"
---

# Consolidate tracks for time-aligned interchange

1. Select the tracks and optionally make a time selection. Open `File > Consolidate/Export tracks…` to create track files without the track FX, fader and pan mix.

2. Choose `Entire project`, `Time selection` or a custom range. Apply the same start and end across all tracks or only the selected tracks.

3. Set `Ignore silence shorter than` above the longest gap to keep silence inside continuous files. Lower thresholds can divide sparse tracks into several files.

![Common export start](./assets/diagram.svg)

4. Choose channels, sample rate and resample mode. For WAV specify the bit depth and BWF settings. Review MIDI handling separately for tracks containing note data.

5. Set the output directory. Leave `Update project with consolidated files` off to preserve the existing edit layout, or enable it and provide a new project filename.

6. Click `Process`. Import continuous files at the same start in the receiving DAW. For printed track processing choose `Selected tracks (stems)` under `File > Render…`.
