---
name: audition-center-channel
title: "Center Channel Extractor separation and bleed"
description: "Isolate or attenuate shared stereo content by position, frequency range and phase similarity."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Center Channel Extractor", "Stereo Imagery", "Phase Discrimination"]
sources:
  - title: "Stereo imagery effects | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/stereo-imagery-effects.html"
  - title: "Use Audition to analyze phase, frequency, & amplitude | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/analyzing-phase-frequency-amplitude.html"
---

# Center Channel Extractor separation and bleed

Anything equally centered can follow the extraction, including bass and percussion. Stereo reflections can remain on the sides.

1. Open `Effects > Stereo Imagery > Center Channel Extractor` on stereo audio. Set **Extract** to **Center** or use **Custom** to specify phase, pan and delay.

2. Set **Frequency Range** to a voice or bass range, or define custom cutoffs so other frequencies pass through.

![Stereo input · Left and right · Center · Shared content · Sides · Residual image](./assets/diagram.svg)

3. Lower **Center Channel Level** to reduce common material. To isolate it, retain center and lower **Side Channel Levels**.

4. Under **Discrimination**, move **Crossover Bleed** right for stronger separation or left for a smoother blend. Try **Phase Discrimination** between 2 and 7.

5. Under **Advanced**, try **FFT Size** 4096–8192. More **Overlays** smooth transitions but can smear attacks and increase processing time.
