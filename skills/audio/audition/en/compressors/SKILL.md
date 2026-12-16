---
name: audition-compressors
title: "Single-band, multiband and tube compression"
description: "Control gain reduction across the full signal or isolate it to one of four frequency bands."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Single-band Compressor", "Multiband Compressor", "Tube-modeled Compressor"]
sources:
  - title: "Apply amplitude and compression effects to audio | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/amplitude-compression-effects.html"
  - title: "Using effects control in Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/applying-effects/effects-controls.html"
---

# Single-band, multiband and tube compression

A full-band detector can pull down the whole mix on a bass peak. Separate crossovers confine that response.

1. In `Effects > Amplitude and Compression` choose **Single-band Compressor**. Set **Threshold** and **Ratio**. At 3∶1, 9 dB above threshold becomes 3 dB above before makeup gain.

2. Shorten **Attack** to catch peaks or lengthen it to pass attacks. Set **Release** so gain recovers between events without tracking each low-frequency cycle.

![Single-band · One gain curve · Multiband · Three crossovers · Tube-modeled · Compression and color](./assets/diagram.svg)

3. In **Multiband Compressor**, drag the three **Crossover** boundaries. Use band **Solo** to locate a problem and **Bypass** to hear that band uncompressed.

4. Watch each **Gain Reduction** meter while adjusting thresholds. Hold **⌥⇧** (Alt+Shift) to link controls temporarily, preserving differences between bands.

5. Use **Tube-modeled Compressor** when harmonic coloration is useful. Match **Output Gain** to bypass level to hear the change in tone independently of volume.
