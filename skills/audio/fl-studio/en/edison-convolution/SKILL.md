---
name: fl-studio-edison-convolution
title: "Edison Blur and convolution reverb"
description: "Spread transients in time or imprint an impulse response on a waveform selection."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Edison", "Blur", "Convolution reverb"]
sources:
  - title: "Image-Line · Edison - Menu buttons"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Edison_3.htm"
  - title: "Image-Line · Audio Editor - Blur Tool"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/editortool_blur.htm"
  - title: "Image-Line · Audio Editor - Convolution Reverb"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/editortool_reverb.htm"
---

# Edison Blur and convolution reverb

1. In Edison drag across the waveform and open `Tools > Blur` (**⌘B**, **Ctrl+B**). Preview applies a convolution window to the selected sound.

2. Increase Amount to widen the window and soften brief peaks. Mix blends the original attack with its smeared version.

3. Enable Use data outside selection when neighboring audio should contribute across the boundaries. Disable it to isolate the material feeding the process.

![Transient → Short attack · Blur → Wider window · Impulse response → Decaying tail](./assets/diagram.svg)

4. For a specific response open `Tools > Convolution reverb` (**⌘R**, **Ctrl+R** with Edison focused). Load an impulse into the Impulse panel and adjust Dry and Wet independently.

5. Preview the end of the selection for a truncated decay. Include extra trailing silence when needed. Accept writes the result into Edison’s waveform buffer.
