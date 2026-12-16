---
name: fl-studio-patcher-bands
title: "Frequency Splitter bands in Patcher"
description: "Expose separate band outputs, set crossovers and recombine without doubling the main mix."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Patcher", "Frequency Splitter", "Crossover"]
sources:
  - title: "Image-Line · Patcher"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Patcher.htm"
  - title: "Image-Line · Frequency Splitter"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Frequency%20Splitter.htm"
---

# Frequency Splitter bands in Patcher

1. Open `Mixer > effect slot > Patcher > Map`. Add Frequency Splitter and connect From FL Studio’s yellow output to its input.

2. Set Bands to 2 for a single Low cutoff, or 3 for separate Low and High crossovers. Move the frequency controls to define the middle band.

3. Right-click the splitter module > `Outputs > Audio` and enable the needed additional outputs. Assign separate Sends destinations for Low, Mid and High to match the enabled ports.

![Low → Below crossover · Mid → Between cutoffs · High → Above crossover](./assets/diagram.svg)

4. Connect each band to its processor and sum the branches at To FL Studio. Remove the parallel Main output and direct bypass. Solo each send with its switch’s right-click to identify it.

5. Minimum phase runs without crossover latency. Linear phase preserves phase alignment at the cost of latency. Use identical crossover settings when comparing processed and bypassed bands.
