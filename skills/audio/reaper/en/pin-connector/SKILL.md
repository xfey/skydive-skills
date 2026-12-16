---
name: reaper-pin-connector
title: "Multichannel tracks and plug-in pins"
description: "Keep a dry stereo pair intact while writing processed output to a second pair."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Plugin pin connector", "Track channels", "Parallel"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 342"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=342"
  - title: "REAPER Videos · The Plugin Pin Connector"
    url: "https://www.reaper.fm/videos.php#NIhFXvkB120"
---

# Multichannel tracks and plug-in pins

1. Open `Route` on the track and set `Track channels` to 4. These internal channels travel through one FX chain independently of physical outputs.

2. Select a stereo FX. Click the in/out button near `Param`, often marked `2 in 2 out`, to open the plug-in pin connector.

3. Rows represent track channels and columns represent plug-in pins. In the input grid keep channel 1 connected to left and 2 to right.

![Stereo FX output pins](./assets/diagram.svg)

4. In the output grid clear the intersections for 1/2. Connect the left output to 3 and the right to 4. Select `Pass through unmapped output channels` to preserve 1/2.

5. For another processor on the wet branch, map both its inputs and outputs to 3/4. Leaving its inputs on 1/2 feeds it the dry signal again.

6. Use a channel mixer FX to sum both pairs back to 1/2, or send 3/4 to 1/2 on a separate return. A stereo parent send alone may omit the wet pair.
