---
name: audition-spectral-selection
title: "Spectral selections and harmonic masks"
description: "Isolate narrow bands, follow pitch drift and weight a selection with brush opacity."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Marquee", "Lasso", "Paintbrush", "Auto-Selection"]
sources:
  - title: "Selecting audio & audio ranges in Adobe audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/selecting-audio.html"
  - title: "Display audio in the Waveform Editor with Adobe Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/displaying-audio-waveform-editor.html"
  - title: "Applying noise reduction techniques and restoration effects | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/noise-reduction-restoration-effects.html"
---

# Spectral selections and harmonic masks

A spectral selection limits processing in both time and frequency. Unselected bands can continue through the edit.

1. In Waveform open **Spectral Frequency Display** with **⇧D** (Shift+D). Use **Marquee Selection** for a rectangular patch. Drag its edges to narrow the band.

2. Draw around curved traces with **Lasso Selection**. For lasso or brush, **Shift**-drag adds and **Option**-drag (Alt-drag) subtracts.

![Marquee · Time × frequency · Lasso · Trace the contour · Harmonics · 220 · 440 · 660 Hz](./assets/diagram.svg)

3. Set **Paintbrush Selection** size to the trace width. Lower **Opacity** for partial attenuation. Repeated strokes increase the weight.

4. On a linear ruler, select the fundamental and Shift-drag around its multiples. For 220 Hz, the next two bands are 440 and 660 Hz. Exclude unrelated crossings.

5. In **Spectral Displays** enable playback of selected frequencies only to hear the mask. Reduce gain in the selection, then clear it to hear all bands together.

6. For automatic targeting of a stationary harmonic series, select the time range and open `Effects > Noise Reduction/Restoration > DeHummer`. Set **Frequency** to the fundamental and **Number of Harmonics** to cover the peaks. This filters the series without drawing a mask.
