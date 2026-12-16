---
name: reaper-universal-tracks
title: "Universal tracks, media and buses"
description: "Use the same track for file playback, instrument input, video or a return."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Track", "Input", "FX", "Routing"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 59"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=59"
  - title: "REAPER Videos · Creating New Tracks"
    url: "https://www.reaper.fm/videos.php#Y8PgOA1zAwA"
  - title: "Cockos · REAPER User Guide 7.86 · p. 405"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=405"
---

# Universal tracks, media and buses

1. `Track > Insert new track` **⌘T** (**Ctrl+T**) creates a track. Double-click its name field to label it. The controls stay the same as its role changes.

2. Place the edit cursor and use `Insert > Media file…` to bring in audio or video. The rectangle in the arrange view is an item with its own start and length.

3. Open `View > Video` to see the picture. The track fader controls the clip’s audio level. Use `Video processor` in track FX for picture operations.

![One track type](./assets/diagram.svg)

4. Choose `Insert > New MIDI item` and double-click the item to enter notes. Click `FX` and add a synth such as `ReaSynth` to generate audio.

5. Put audio processors after the instrument. An audio effect before it receives audio already on the track, before the synth contributes its output.

6. For a bus, leave the lane empty. Open `Route > Add new receive…` and choose a source track. Incoming audio passes through the bus FX and fader.
