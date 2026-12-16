---
name: ableton-live-set-templates
title: "Set templates and default tracks"
description: "Separate the startup Set, reusable configurations and defaults for newly inserted tracks."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Templates", "Default Set", "Track Defaults"]
sources:
  - title: "Ableton · Live 12 · Managing Files and Sets"
    url: "https://www.ableton.com/en/live-manual/12/managing-files-and-sets/"
  - title: "Ableton · Live 12 · Working with Instruments and Effects"
    url: "https://www.ableton.com/en/live-manual/12/working-with-instruments-and-effects/"
---

# Set templates and default tracks

Set templates carry a complete layout. Track defaults supply the device chain and mixer settings on each new track of that type.

1. Configure tracks, returns, devices and routing. Use `File > Save Live Set As Default Set…` for the starting configuration.

2. Choose `File > Save Live Set As Template…` for an additional configuration. This leaves the startup choice in place.

3. Load a Set from `Templates` in the browser. It opens as `Untitled.als`. Save the working Set under its own name.

![Which configuration loads?](./assets/diagram.svg)

4. Right-click a configured track title and choose `Save as Default Audio Track` or `Save as Default MIDI Track`.

5. Insert an audio track with **⌘T** (**Ctrl+T**) or a MIDI track with **⇧⌘T** (**Ctrl+Shift+T**). Existing tracks keep their settings.
