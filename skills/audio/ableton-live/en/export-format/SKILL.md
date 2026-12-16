---
name: ableton-live-export-format
title: "PCM export, normalization and dither"
description: "Select delivery precision, avoid repeated dithering and control analysis sidecars and MP3 output."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["PCM", "Dither", "Normalize", "Bit Depth"]
sources:
  - title: "Ableton · Live 12 · Managing Files and Sets"
    url: "https://www.ableton.com/en/live-manual/12/managing-files-and-sets/#exporting-audio-and-video"
  - title: "Ableton · Live 12 · Live Keyboard Shortcuts"
    url: "https://www.ableton.com/en/live-manual/12/live-keyboard-shortcuts/"
---

# PCM export, normalization and dither

Use `File > Export Audio/Video` (**⇧⌘R**, **Ctrl+Shift+R**). Sample rate sets time resolution. PCM bit depth sets amplitude precision.

1. Set `Sample Rate` and enable `Encode PCM`. Choose WAV, AIFF or FLAC and a supported bit depth. For later processing choose **32-bit WAV** without dither.

2. `Normalize` raises the highest peak to full scale. It does not match perceived loudness and can change level relationships between files.

3. For final reduction to **24 or 16 bits**, apply dither once. `Triangular` is the default. `Rectangular` adds less noise with more quantization error.

![Peak and bit-depth processing](./assets/diagram.svg)

4. Reserve `POW-r` 1, 2 or 3 noise shaping for final delivery. Avoid another bit-depth reduction or mastering pass afterward.

5. `Create Analysis File` adds an `.asd` for Live reuse. MP3 encoding can produce a **320 kbps** copy alongside PCM.
