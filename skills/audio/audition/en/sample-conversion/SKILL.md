---
name: audition-sample-conversion
title: "Convert Sample Type and dither shaping"
description: "Resample, change channel count and dither the final reduction to integer PCM."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Convert Sample Type", "Dither", "Noise Shaping", "PCM"]
sources:
  - title: "Working with sample types | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/converting-sample-types.html"
  - title: "Learn and understand the default keyboard shortcuts | Audition"
    url: "https://helpx.adobe.com/audition/desktop/keyboard-shortcuts/default-keyboard-shortcuts.html"
  - title: "Save and export audio files in Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/saving-and-exporting/saving-exporting-files1.html"
---

# Convert Sample Type and dither shaping

Sample rate sets the available bandwidth. Bit depth sets the precision of each sample. Changing one leaves the other independently adjustable.

1. In Waveform press **⇧T** (Shift+T) or choose `Edit > Convert Sample Type`. Enter the destination **Sample Rate**. At 44.1 kHz the Nyquist limit is 22.05 kHz.

2. For downsampling raise **Advanced > Quality** and enable **Pre/Post Filter** to suppress aliasing. Upsampling cannot recover missing high frequencies.

![Resample · 48 → 44.1 kHz · Bit depth · 32-bit float → 16-bit · Dither · Decorrelate error](./assets/diagram.svg)

3. Choose **Channels**. For a stereo-to-mono average set **Left Mix** and **Right Mix** to 50% each. Opposite-polarity content can cancel.

4. Keep **32-bit float** through intermediate processing. Select **24-bit** or **16-bit** integer PCM for delivery as required. Leave headroom before integer conversion.

5. Enable **Dithering** once at final bit-depth reduction. **Triangular** is a general starting distribution. **Noise Shaping** redistributes noise by frequency and is disabled below 32 kHz.
