---
name: ableton-live-track-routing
title: "Track I/O, monitor modes and signal taps"
description: "Choose where audio leaves a source chain and when input replaces clip playback on the receiving track."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Routing", "Monitor", "Pre FX", "Post Mixer"]
sources:
  - title: "Ableton · Live 12 · Routing and I/O"
    url: "https://www.ableton.com/en/live-manual/12/routing-and-i-o/"
  - title: "Ableton · Live 12 · Live Keyboard Shortcuts"
    url: "https://www.ableton.com/en/live-manual/12/live-keyboard-shortcuts/"
---

# Track I/O, monitor modes and signal taps

The upper routing chooser selects a source or destination. The lower chooser picks the channel or internal point within it.

1. Show In/Out with **⌥⌘I** (**Ctrl+Alt+I**). On a receiving audio track set `Audio From` to the source track.

2. Choose `Pre FX` for audio before the source devices or `Post FX` for processed audio independent of source fader moves.

3. `Post Mixer` follows the source mixer as well. Use the receiving track’s `Audio To` to route its output onward.

![Input → devices → mixer](./assets/diagram.svg)

4. `Monitor > In` always passes input and suppresses track clips. `Auto` passes input when armed except during clip playback.

5. `Off` lets the track record input without passing it through to the output. Use this for direct hardware monitoring or to avoid doubling a routed source.
