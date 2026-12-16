---
name: reaper-routing-matrix
title: "Routing Matrix and hardware outputs"
description: "Read track intersections and route an independent cue mix to an interface pair."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Routing Matrix", "Hardware Outputs", "Cue mix"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 49"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=49"
  - title: "REAPER Videos · The Routing Matrix"
    url: "https://www.reaper.fm/videos.php#oAfF6lNlMQk"
---

# Routing Matrix and hardware outputs

1. Open `View > Routing Matrix` **⌥R** (**Alt+R**). In the default orientation read source rows against destination columns. Hover over a cell to identify both ends.

2. Click an empty track-to-track cell to create a send. Right-click the occupied cell to adjust level, pan, channels and send mode.

3. For an independent cue bus, connect each source row to the bus column. Set each send to `Pre-Fader (Post-FX)` and mix with send levels.

![Source × destination](./assets/diagram.svg)

4. In `Preferences > Audio > Device` expose the desired hardware outputs. Locate their columns in the matrix or open the bus’s `Route > Add new hardware output…`.

5. Map bus audio 1/2 to interface outputs 3/4. A post-fader hardware send lets the bus fader act as the cue volume control.

6. Clear the cue bus’s master send if it should reach only that hardware pair. Check the master row for any second feed to the same sockets.
