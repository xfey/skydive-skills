---
name: ableton-live-utility
title: "Utility gain staging, width and Bass Mono"
description: "Control level at a device boundary, isolate sides and collapse only the bass to mono."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Utility", "Bass Mono", "Width", "DC"]
sources:
  - title: "Ableton · Live 12 · Live Audio Effect Reference"
    url: "https://www.ableton.com/en/live-manual/12/live-audio-effect-reference/#utility"
---

# Utility gain staging, width and Bass Mono

Place `Utility` before a processor to change its drive or after it to trim output. Track volume remains available for mixing.

1. Automate `Gain` from **−∞ to +35 dB**. Placing Utility’s `Mute` before a delay stops new input while existing repeats decay.

2. With stereo input, `Width` at **0%** sums to mono, **100%** preserves the image and higher values emphasize differences.

3. Right-click Width and choose `Mid/Side Mode`. **100M** isolates the mid signal and **100S** the sides. Left or Right channel selection disables width controls.

![Stereo spread by frequency](./assets/diagram.svg)

4. Enable `Bass Mono` and set **50–500 Hz**. Use `Bass Mono Audition` to hear only the affected low band.

5. `DC` filters DC offset and very low subsonic energy. The two phase switches invert channel polarity independently.
