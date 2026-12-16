---
name: ableton-live-rack-zones
title: "Instrument and MIDI Effect Rack zones"
description: "Layer parallel chains or split note, velocity and selector ranges with independent fade edges."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Instrument Rack", "MIDI Effect Rack", "Chain Selector"]
sources:
  - title: "Ableton · Live 12 · Instrument, Drum and Effect Racks"
    url: "https://www.ableton.com/en/live-manual/12/instrument-drum-and-effect-racks/#zones"
  - title: "Ableton · Live 12 · Live Keyboard Shortcuts"
    url: "https://www.ableton.com/en/live-manual/12/live-keyboard-shortcuts/"
---

# Instrument and MIDI Effect Rack zones

A note enters every chain where all active zones match. Instrument Racks output audio. MIDI Effect Racks feed MIDI onward to an instrument.

1. Select device titles and press **⌘G** (**Ctrl+G**). Include an instrument for an Instrument Rack or group MIDI effects alone. Open the Chain List.

2. Drop devices into separate rows. In `Key`, drag the lower bar edges to split the keyboard. Overlap zones to play layers together.

3. Use `Vel` for **1–127** velocity windows. Drag the thin upper edges to fade incoming note velocities across key or velocity boundaries.

![Which chains receive a note?](./assets/diagram.svg)

4. In `Chain`, position each zone along **0–127**. Move the Chain Selector above the ruler or map it to a Macro.

5. Selector fades scale audio level in an Instrument Rack and note velocity in a MIDI Effect Rack. Without fades, released audio tails can decay naturally.
