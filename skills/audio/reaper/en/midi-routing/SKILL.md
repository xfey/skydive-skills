---
name: reaper-midi-routing
title: "MIDI bus filtering and JSFX remapping"
description: "Filter events by source channel, remap their destination and target a specific instrument."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["MIDI buses", "Channels", "JSFX", "MIDI routing"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 356"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=356"
  - title: "REAPER Videos · Creating MIDI Sends"
    url: "https://www.reaper.fm/videos.php#YTQVIHPKzc0"
---

# MIDI bus filtering and JSFX remapping

1. Drag `Route` from a MIDI source to an instrument track. In the send set `Audio` to `None` and open the two `MIDI` selectors.

2. The left selector filters the source. Choose channel 2 to exclude events on other channels. `All` accepts the channels on the selected bus.

3. The right selector remaps passing events. A 2 → 5 send puts channel 2 events on channel 5. A destination of `All` preserves incoming channels.

![Filter before remapping](./assets/diagram.svg)

4. For more independent streams select a bus as well. Each bus carries 16 channels. In routing displays `4/2` means bus 4, channel 2.

5. Open the receiving instrument’s pin connector and its `I/O > MIDI input` menu. Choose the receiving bus. Ordinary plug-ins default to bus 1.

6. Search `FX` for `MIDI Router/Transpose` or `MIDI Transpose Notes`. Place the JSFX before the synth and match its MIDI bus so it processes the notes before synthesis.
