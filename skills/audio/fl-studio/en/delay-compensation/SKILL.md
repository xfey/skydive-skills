---
name: fl-studio-delay-compensation
title: "Automatic and manual delay compensation"
description: "Align delayed inserts, correct plugin latency reports and distinguish input placement offsets."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["APDC", "Track latency", "Input delay"]
sources:
  - title: "Image-Line · Mixer Track Effects"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer_trackprops.htm"
  - title: "Image-Line · Mixer Menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer_mixermenu.htm"
---

# Automatic and manual delay compensation

1. Open the Mixer (**F9**) and choose `Mixer menu > Plugin delay compensation > Automatic`. APDC reads reported processing delays and holds faster signal paths to align their outputs.

2. Hover over an FX slot for reported latency in the Hint Bar. An orange track clock indicates detected latency. Recheck after changing look-ahead or oversampling.

3. Click the track latency clock for manual compensation. Set in samples offers precise offsets. At 48 kHz, 48 samples equal 1 ms. Manual offsets add to APDC.

![Direct → Earlier path · Plugin latency → Delayed path · APDC → Aligned transients](./assets/diagram.svg)

4. For a consistently incorrect report use `Wrapper settings > Info > Latency`. A per-plugin correction locates the delay within the chain for Compensate automations.

5. Use the separate Input delay compensation control for recorded clip placement. Positive recording offsets move late recordings left. Changing the audio buffer changes monitoring latency.
