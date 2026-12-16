---
name: ableton-live-return-sends
title: "Return tracks, Pre/Post and Sends Only"
description: "Share effects across tracks or build a fader-independent monitor mix using per-return tap settings."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Return Tracks", "Pre/Post", "Sends Only"]
sources:
  - title: "Ableton · Live 12 · Mixing"
    url: "https://www.ableton.com/en/live-manual/12/mixing/#return-tracks-and-the-main-track"
  - title: "Ableton · Live 12 · Routing and I/O"
    url: "https://www.ableton.com/en/live-manual/12/routing-and-i-o/"
  - title: "Ableton · Live 12 · Live Keyboard Shortcuts"
    url: "https://www.ableton.com/en/live-manual/12/live-keyboard-shortcuts/"
---

# Return tracks, Pre/Post and Sends Only

Each return has one Pre/Post choice shared by all sends feeding it. Source tracks retain independent send amounts.

1. Use `Create > Insert Return Track` or **⌥⌘T** (**Ctrl+Alt+T**). Load the shared effect and set it fully wet for parallel use.

2. Show `Sends` under `View > Mixer Controls`. Raise the corresponding send on each source and adjust the return fader for the combined level.

3. Set the return’s switch to `Post` to follow source volume, pan and track activation. `Pre` taps before those controls.

![Send position relative to mixer](./assets/diagram.svg)

4. For a separate monitor mix use Pre and route the return to its own hardware output.

5. Select `Audio To > Sends Only` on a source to suppress its direct route. Return-to-return sends start disabled and can be enabled individually by right-clicking.
