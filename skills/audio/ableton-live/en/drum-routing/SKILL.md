---
name: ableton-live-drum-routing
title: "Drum Rack pad routing, choke and returns"
description: "Map incoming notes to chains, enforce mutual exclusion and extract chains with or without MIDI."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Drum Rack", "Choke", "Return Chains", "Extract Chains"]
sources:
  - title: "Ableton · Live 12 · Instrument, Drum and Effect Racks"
    url: "https://www.ableton.com/en/live-manual/12/instrument-drum-and-effect-racks/#drum-racks"
---

# Drum Rack pad routing, choke and returns

A pad represents an incoming note and all chains assigned to it. Several chains can respond to one pad.

1. Open the Chain List and I/O. `Receive` selects the incoming note and `Play` sets the note delivered to the instrument.

2. Assign mutually exclusive chains to the same `Choke` group (**1–16**). A new hit silences the others. `All Notes` disables Play and Choke.

3. Show returns and drop an audio effect into the return area. A Drum Rack supports up to **six** internal return chains.

![Drum chain signal paths](./assets/diagram.svg)

4. Expose sends and raise the relevant chain send. It taps after the chain fader. Use `Audio To` for the return destination.

5. Unfold the rack in the Session mixer and drag a chain to empty mixer space to extract devices and MIDI. Drag from the rack’s Chain List for devices alone.
