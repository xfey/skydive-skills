---
name: ableton-live-capture-midi
title: "Capture MIDI and overdub modes"
description: "Recover monitored playing, infer an initial tempo and layer notes over a running clip."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Capture MIDI", "Overdub", "Session Record"]
sources:
  - title: "Ableton · Live 12 · Recording New Clips"
    url: "https://www.ableton.com/en/live-manual/12/recording-new-clips/#capturing-midi"
  - title: "Ableton · Live 12 · Live Keyboard Shortcuts"
    url: "https://www.ableton.com/en/live-manual/12/live-keyboard-shortcuts/"
  - title: "Ableton · Live 12.4 release notes"
    url: "https://www.ableton.com/en/release-notes/live-12/#live-124"
---

# Capture MIDI and overdub modes

Capture uses the recent input of armed MIDI tracks and tracks monitored through `In`. Focus determines which view receives new clips.

1. Focus Session or Arrangement and click `Capture MIDI` in the Control Bar after playing. Each monitored track can receive a clip.

2. In **12.0–12.3**, **⇧⌘C** (**Ctrl+Shift+C**) captures MIDI. **12.4** removed that shortcut and assigned it to `Copy Time` in Arrangement. Use the button.

3. In an empty, stopped Set, end on the next downbeat. Live estimates **80–160 BPM**, sets loop boundaries and starts playback.

![Where captured notes go](./assets/diagram.svg)

4. With clips present or playback running, capture follows the existing tempo. Play over a running clip on the same track to add notes to it.

5. For deliberate passes, arm the track and toggle `Session Record` over a playing Session clip. In Arrangement enable `MIDI Arrangement Overdub` with recording to retain earlier notes.
