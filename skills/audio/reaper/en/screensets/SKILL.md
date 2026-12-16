---
name: reaper-screensets
title: "Track Views and Windows screensets"
description: "Recall project-specific track visibility separately from reusable window arrangements."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Screensets", "Track Views", "Windows", "Track Manager"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 228"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=228"
  - title: "REAPER Videos · Screensets - Part 1 - Windows"
    url: "https://www.reaper.fm/videos.php#HnFVhBhyzkY"
---

# Track Views and Windows screensets

1. Use `View > Screensets/Layouts` **⌘E** (**Ctrl+E**). Choose `Track views` for settings stored in the current `.RPP`.

2. Set track heights and timeline zoom. In `View > Track Manager` choose which tracks appear in the track panel and mixer.

3. Select a slot, click `Save` and name it. Include visibility and height as needed. Exclude horizontal position to recall a track set without jumping in time.

![Recall scope](./assets/diagram.svg)

4. By default **⇧F4–⇧F6** (**Shift+F4–F6**) save the first three track views. **F4–F6** load them. Saving to an occupied slot replaces that view.

5. Arrange floating windows and dockers, then use the `Windows` tab to save a global screenset. Choose the included window types in the save dialog.

6. Use **⇧F7–⇧F9** (**Shift+F7–F9**) to save the first three window sets and **F7–F9** to recall them. Double-click any named slot to load it.
