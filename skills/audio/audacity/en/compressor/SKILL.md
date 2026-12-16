---
name: audacity-compressor
title: "Compressor curve, timing and legacy mode"
description: "Set the modern compressor’s transfer curve and transient response or reproduce the older peak-based behavior."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Compressor", "Ratio", "Lookahead (ms)", "Legacy Compressor"]
sources:
  - title: "Audacity Manual · Compressor"
    url: "https://manual.audacityteam.org/man/compressor.html"
  - title: "Audacity Manual · Legacy Compressor"
    url: "https://manual.audacityteam.org/man/legacy_compressor.html"
  - title: "Audacity Manual · Effect Menu"
    url: "https://manual.audacityteam.org/man/effect_menu.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Compressor curve, timing and legacy mode

Audacity 3.6 introduced a compressor with a variable knee, lookahead and explicit make-up gain. Legacy settings do not map one to one.

1. Open `Effect > Volume and Compression > Compressor`. Set `Threshold (dB)` where reduction should begin and `Ratio` for the slope above it.

2. With a hard knee, −18 dB threshold and 4:1 ratio, a steady −6 dB input exceeds threshold by 12 dB. Only 3 dB remains above it, yielding −15 dB before make-up.

3. Widen `Knee width (dB)` to ease into compression. Shorten `Attack (ms)` for faster reduction or increase `Lookahead (ms)` to anticipate attacks.

![Input above threshold −6 dB · Ratio · 4:1 −15 dB · Make-up gain (dB) Example +3 → −12 dB](./assets/diagram.svg)

4. `Release (ms)` governs recovery. Lengthen it if gain surges between syllables. `Make-up gain (dB)` adds a fixed boost after compression.

5. For the pre-3.6 processor use `Effect > Legacy > Legacy Compressor`. Its `Noise Floor`, `Compress based on Peaks` and optional 0 dB make-up follow the older model.
