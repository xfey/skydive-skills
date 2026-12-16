---
name: gimp-threshold-posterize
title: "Threshold intervals and Posterize levels"
description: "Choose a binary mask or a reduced set of tonal steps per channel."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Threshold", "Posterize", "Binary mask", "Quantization", "Color"]
sources:
  - title: "GIMP 3.0 — Threshold"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-threshold.html"
  - title: "GIMP 3.0 — Posterize"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-posterize.html"
---

# Threshold intervals and Posterize levels

Threshold classifies pixels by a range. Posterize quantizes each channel separately.

`Colors > Threshold`

1. Choose a channel with useful separation. Drag across the histogram to define both ends of the white interval.
2. On an 8-bit scale **128–255** keeps bright values white. **80–160** instead isolates a band and makes both extremes black.
3. Use the automatic threshold as a starting point. For soft edges use Levels because binary classification discards partial coverage.

![Interval · Binary mask · Quantization](./assets/diagram.svg)

4. For discrete tones choose `Colors > Posterize` on the original. Two levels per RGB channel allow up to eight color combinations.
5. Increase levels until important transitions survive. For an exact export palette use indexed conversion on a copy.
