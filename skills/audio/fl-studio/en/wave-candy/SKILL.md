---
name: fl-studio-wave-candy
title: "Wave Candy metering and stereo analysis"
description: "Follow the selected insert and read waveform, spectrum, peak and stereo displays."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Wave Candy", "Spectrum", "Vectorscope"]
sources:
  - title: "Image-Line · Wave Candy - Visual Effect"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Wave%20Candy.htm"
  - title: "Image-Line · Mixer Explained"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer.htm"
---

# Wave Candy metering and stereo analysis

1. Load Wave Candy on the `Current (C)` track in the Mixer (**F9**) to monitor the selected Mixer track, or place it in a fixed slot to observe one point in the effect chain.

2. Choose Oscilloscope for amplitude over time. Adjust the time window to separate transients or reveal individual cycles. HOLD freezes a display for reading.

3. In Spectrum view frequency increases from bottom to top and color represents intensity. Compare sustained horizontal bands against brief broadband attacks.

![Oscilloscope → Amplitude over time · Peak meter → Left / right · Vectorscope → Mono ↔ wide](./assets/diagram.svg)

4. Choose Meter and select Peak for left and right peak readings. Hold time keeps the highest mark visible while Decay speed changes how rapidly the bars fall.

5. In Vectorscope a centered mono signal draws a vertical line. Left or right bias tilts it. A horizontal spread indicates strong channel differences worth checking with the Mixer’s mono merge.
