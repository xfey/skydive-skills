---
name: reaper-track-wiring
title: "Track Wiring Diagram and send handles"
description: "Trace connections through inserts and create sends from three points on a track box."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Track Wiring Diagram", "FX", "Routing"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 52"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=52"
  - title: "Cockos · REAPER User Guide 7.86 · p. 51"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=51"
---

# Track Wiring Diagram and send handles

1. Open `View > Track Wiring` or run `View: Show track wiring diagram` in **?** > `Main`. Drag track boxes by their headers to separate crossing paths.

2. Follow the lines between boxes. Click an FX name to open the plug-in and use its pin connector to inspect channel assignments within that track.

3. Hover inside a source box to reveal the small plus signs on its left. Drag the sign beside the first FX to a destination for a pre-FX send.

![Drag from the plus sign](./assets/diagram.svg)

4. Drag from the plus beside `Fader` for processed audio taken before the fader. Clicking the word `Fader` opens the full track routing window.

5. Drag from the plus beside `Master` for a post-fader send that follows pan and level. The drop target determines which track receives it.

6. Click `Send` on an existing route to edit its controls. Trace both the parent line and explicit sends when the same signal reaches the master twice.
