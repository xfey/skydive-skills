---
name: reaper-parameter-links
title: "LFO, MIDI and FX parameter links"
description: "Scale or invert another control, follow a MIDI CC or synchronize a repeating modulation."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Parameter Modulation/Link", "LFO", "MIDI CC", "Scale"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 395"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=395"
  - title: "REAPER Videos · Parameter Modulation with an LFO"
    url: "https://www.reaper.fm/videos.php#K9OdMf8A92A"
  - title: "Cockos · REAPER User Guide 7.86 · p. 397"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=397"
---

# LFO, MIDI and FX parameter links

1. Move the destination knob first. Open `Param > Parameter modulation/MIDI link` or use **?** > `Main` and `FX: Show parameter modulation/link for last touched FX parameter`.

2. Enable parameter modulation. Set the resting value with the baseline slider. An active envelope for that knob overrides the static baseline.

3. Enable `LFO`, choose a waveform and set `Speed`. Use `Tempo sync` for beat-relative cycles. `Phase` shifts the waveform and `Strength` controls depth.

![Control sources](./assets/diagram.svg)

4. For a follower enable `Link from MIDI or FX parameter` and open the selector below it. Pick a source FX and parameter in the same chain.

5. With baseline and `Offset` at zero, `Scale` of 100% maps the full normalized range. For inversion start at a high baseline and use negative scale. The two controls can have different units.

6. For a MIDI source choose `MIDI` in that selector and specify bus, channel and CC. Feed matching MIDI to the track and keep it available up to the target FX.
