---
name: reaper-folder-tracks
title: "Folder boundaries and parent sends"
description: "Define a submix by track order and trace its path through nested parents."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Folder", "Parent send", "Master"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 100"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=100"
  - title: "REAPER Videos · 10. Folders"
    url: "https://www.reaper.fm/videos.php#GGY4UYBbxyM"
---

# Folder boundaries and parent sends

1. Insert a track above the intended children. Click its folder control until the tooltip reads `Track is folder`. Tracks below move one indent deeper.

2. Cycle the last child’s control to `Track is last track in folder`. That track still feeds the folder. The next track returns to the outer level.

3. Open a child’s `Route` window. With its parent send enabled, channels 1/2 normally go to the immediate folder. A top-level track sends to the master.

![Folder depth](./assets/diagram.svg)

4. Place shared processing in the folder’s `FX` chain. The folder fader controls the summed output. Its own media also joins that mix.

5. **⌥-click** (**Alt-click**) `Route` to toggle the master or parent path. Disable it on a child sent exclusively to a different bus to avoid a duplicate path.

6. Click the folder’s compact control to change child heights. To change membership instead, drag a track vertically and use the insertion line’s indentation as the depth guide.
