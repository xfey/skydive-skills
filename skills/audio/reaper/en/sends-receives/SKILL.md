---
name: reaper-sends-receives
title: "Drag sends and choose the signal tap"
description: "Predict whether insert processing, fader rides and pan reach a destination."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Sends", "Receives", "Pre-Fader", "Post-Fader"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 49"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=49"
  - title: "REAPER Videos · Types of Sends"
    url: "https://www.reaper.fm/videos.php#q2doJ2NBpmE"
---

# Drag sends and choose the signal tap

1. Drag the source track’s `Route` (I/O) button onto the destination track panel. Open `Route` at either end. Its send and the corresponding receive edit the same connection.

2. Alternatively use `Add new send…` or `Add new receive…`. Set `Audio` source and destination pairs and choose `MIDI` → `None` for an audio-only return.

3. Select `Pre-Fader (Pre-FX)` for a feed taken before track inserts. Changing the sending track’s EQ or fader leaves that feed unchanged.

![Three send paths](./assets/diagram.svg)

4. `Pre-Fader (Post-FX)` includes the insert chain while keeping the send level independent of the track fader. Set the balance with the send’s own controls.

5. `Post-Fader (Post-Pan)` follows track level and pan. On a shared reverb return, keep the source’s direct path and set the reverb fully wet.

6. Mute a send in the routing window to isolate that path. Use its remove control to delete the connection at both ends.
