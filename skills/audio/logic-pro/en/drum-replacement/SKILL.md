---
name: logic-pro-drum-replacement
title: "Drum replacement and MIDI doubling"
description: "Detect drum transients, select a trigger note and offset the new instrument against the source."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Drum Replacement", "Doubling", "Trigger Note"]
sources:
  - title: "Apple · Logic Pro · Replace or double drum sounds"
    url: "https://support.apple.com/guide/logicpro/replace-or-double-drum-sounds-lgcpc6df7141/mac"
---

# Drum replacement and MIDI doubling

Logic derives a software instrument region from the attacks on the selected audio track.

1. Select an audio track containing a single drum and press **⌃D** (`Track > Replace or Double Drum Track`). Choose Kick, Snare, Tom or Other in `Instrument`.

2. `Replacement` mutes the source track’s regions on completion. `Doubling` leaves them audible with the triggered instrument.

3. Adjust `Relative Threshold` while watching trigger positions. Raise it to reject spill and lower it to recover softer strikes.

![Transients above threshold](./assets/diagram.svg)

4. Choose `Trigger Note` after the instrument. `Auto` selects its default key. A manual note selects a different mapped sound without changing detection.

5. Loop the relevant range and click `Preview`. Set `Timing Offset` below zero for an earlier attack or above zero for a later one. Confirm to edit the generated MIDI.
