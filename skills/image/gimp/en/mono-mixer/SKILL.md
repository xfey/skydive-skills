---
name: gimp-mono-mixer
title: "Mono Mixer grayscale weights"
description: "Separate equally bright colors in monochrome using custom RGB contributions."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Mono Mixer", "Grayscale", "Desaturate", "RGB", "Color"]
sources:
  - title: "GIMP 3.0 — Mono Mixer"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-mono-mixer.html"
  - title: "GIMP 3.0 — Desaturate"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-desaturate.html"
---

# Mono Mixer grayscale weights

The filter produces neutral pixels within an RGB document. Other layers can retain their color.

`Colors > Components > Mono Mixer`

1. Compare the channels with weights **1,0,0**, **0,1,0** and **0,0,1**. Identify which separates the important tones.
2. Start with **0.3, 0.6, 0.1** for red, green and blue. A sum of 1 preserves equal-channel gray in the unnormalized mix.
3. Increase one weight while reducing another to change relative brightness. Strong blue weighting can emphasize noise.

![Color inputs · Channel weights · Monochrome](./assets/diagram.svg)

4. Enable luminosity preservation to normalize a mix with a large total. Inspect bright endpoints after any negative weight.
5. For fixed methods compare `Colors > Desaturate > Desaturate`. Use a separate grayscale conversion only if the file must be single-channel.
