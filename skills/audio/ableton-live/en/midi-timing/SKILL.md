---
name: ableton-live-midi-timing
title: "Quantize, Span and MIDI Time Warp"
description: "Move starts toward a grid, reshape note lengths and apply a speed curve inside a selection."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Transform", "Quantize", "Span", "Time Warp"]
sources:
  - title: "Ableton · Live 12 · MIDI Tools"
    url: "https://www.ableton.com/en/live-manual/12/midi-tools/"
  - title: "Ableton · Live 12 · Live Keyboard Shortcuts"
    url: "https://www.ableton.com/en/live-manual/12/live-keyboard-shortcuts/"
---

# Quantize, Span and MIDI Time Warp

Select a time range or notes in a MIDI clip and open `Transform`. With neither selected, transformations use the loop region.

1. Open `Edit > Quantize Settings…` with **⇧⌘U** (**Ctrl+Shift+U**). Choose a division and target starts, ends or both. Quantizing ends changes duration.

2. At **50% Amount** each targeted boundary moves halfway to its grid line. Use **⌘U** (**Ctrl+U**) to reuse quantization settings.

3. Choose `Span`. `Legato` reaches the next onset, `Tenuto` starts from original lengths and `Staccato` shortens articulation. Adjust `Offset` and `Variation`.

![Timing within one selection](./assets/diagram.svg)

4. In `Time Warp` drag breakpoints or set `Time` and `Speed`. `Range` keeps the result inside the original span. `Note End` warps durations too.

5. Enable `Quantize` within Time Warp to snap the result. With `Auto` off, apply the tool with **⌘Enter** (**Ctrl+Enter**).
