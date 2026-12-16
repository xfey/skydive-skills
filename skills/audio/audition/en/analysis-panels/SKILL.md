---
name: audition-analysis-panels
title: "Frequency Analysis and Amplitude Statistics"
description: "Compare averaged spectra, inspect sample peaks and read the distribution of RMS levels."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Frequency Analysis", "Amplitude Statistics", "RMS"]
sources:
  - title: "Use Audition to analyze phase, frequency, & amplitude | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/analyzing-phase-frequency-amplitude.html"
  - title: "Selecting audio & audio ranges in Adobe audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/selecting-audio.html"
---

# Frequency Analysis and Amplitude Statistics

The spectrum describes where the energy falls by frequency. An RMS histogram shows how often each level occurs.

1. In Waveform select an interval. Open `Window > Frequency Analysis` and click **Scan Selection** for an average across the range. A cursor reading describes one instant.

2. Increase **FFT Size** to resolve adjacent peaks. Hover over the graph to read frequency and amplitude. Use a logarithmic scale to expand the low end.

![Frequency Analysis · Hz →   amplitude ↑ · Hold · Overlay two scans · RMS histogram · dB →   count ↑](./assets/diagram.svg)

3. Press **Hold**, select a second interval and scan again with the same FFT and scale. Click the same Hold button to release its trace.

4. In `Window > Amplitude Statistics`, click **Scan Selection**. Compare per-channel peaks, possibly clipped samples and DC offset on **General**.

5. Switch to **RMS Histogram** and choose a channel. A dense cluster locates typical levels for setting a compressor threshold. Rescan after changing the selection.
