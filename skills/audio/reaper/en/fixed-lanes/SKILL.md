---
name: reaper-fixed-lanes
title: "Fixed track lanes and layered playback"
description: "Record separate passes without splitting earlier items and choose which lanes sound together."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Fixed item lanes", "Layers", "Recording"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 169"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=169"
  - title: "REAPER Videos · Recording & Comping & Lanes"
    url: "https://www.reaper.fm/videos.php#5YwwJ4ouvoM"
---

# Fixed track lanes and layered playback

1. Right-click the track panel and enable `Fixed item lanes`. Each lane holds independent items with their own starts, ends and fades.

2. Under `Options > Overlapping recording behavior` choose `Add lanes (new lanes play exclusively)`. The newest lane plays after a pass.

3. `Add lanes in layers (multiple lanes play at once)` keeps layers audible together. Check `Loop recording always adds takes` if loops still collect within one item.

![Independent edges](./assets/diagram.svg)

4. Drag an item into the striped space below the last lane to create another. Right-click a lane button to access lane insertion, naming and playback commands.

5. Click a lane button to hear that lane alone. **⌘-click** (**Ctrl-click**) other buttons to add or remove layers. All playing lanes feed the same track chain.

6. Collapse the display with the lane collapse control to save height. Use the lane buttons to change playback independently of the visible height.
