---
name: reaper-ripple-editing
title: "Ripple scope and timeline continuity"
description: "Close gaps locally or shift the arrangement together with its markers and tempo changes."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Ripple editing", "Tempo map", "Markers"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 139"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=139"
  - title: "REAPER Videos · Ripple Editing"
    url: "https://www.reaper.fm/videos.php#rXwrW5Dc9nE"
---

# Ripple scope and timeline continuity

1. Right-click the ripple toolbar button to choose a mode. **⌥P** (**Alt+P**) cycles off, per-track and all tracks. The toolbar icon shows the current scope.

2. With ripple off, deleting a whole item leaves its time slot open. Moving it changes only the selection and linked items.

3. `Ripple edit per-track` shifts downstream items on affected tracks. Removing a two-second item pulls later items on that track two seconds earlier.

![Delete the middle item](./assets/diagram.svg)

4. `Ripple edit all tracks` extends the shift across tracks, including tracks with no selected item. Use this scope to preserve alignment between later parts.

5. In `Options > Ripple edit settings` inspect `Ripple all affects regions/markers` and `Ripple all affects tempo map`. They control separate timeline data.

6. For a shortcut that always returns to local edits, bind `Set ripple editing off` in **?** > `Main`. It works independently of the starting mode.
