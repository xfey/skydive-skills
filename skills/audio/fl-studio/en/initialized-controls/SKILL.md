---
name: fl-studio-initialized-controls
title: "Initialized controls and playback resets"
description: "Find stored song-start values and remove resets that survive clip deletion."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Initialized controls", "Init song", "Delete event"]
sources:
  - title: "Image-Line · Automation Clips - Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist_automationclip.htm"
  - title: "Image-Line · The Browser"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/browser.htm"
---

# Initialized controls and playback resets

1. Open `Browser > Current project > Initialized controls`. In the expanded pattern tree follow `Current project > Patterns > Initialized controls`. Entries store song-start values.

2. Creating an Automation Clip can save the knob’s current position separately. Deleting or unlinking the clip may leave this initialization active at playback start.

3. Find the matching plugin and parameter, right-click the entry and choose `Delete event`. This clears that stored value while retaining other initialized controls.

![Stored start → Song initialization · Automation → Later changes · Restart → Return to initial](./assets/diagram.svg)

4. To keep a deliberate starting value, set the knob and right-click it > `Init song with this position`. This replaces the value used on restart.

5. If a change occurs partway through playback, inspect the parameter’s Edit events in the active pattern and its linked Automation Clips. Either can take over after initialization.
