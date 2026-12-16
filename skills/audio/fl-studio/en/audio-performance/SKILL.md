---
name: fl-studio-audio-performance
title: "Audio buffers and Smart Disable"
description: "Trade monitoring delay for processing time and exempt plugins that need uninterrupted playback."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Buffer length", "Smart Disable", "ASIO"]
sources:
  - title: "Image-Line · Audio settings"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/envsettings_audio.htm"
  - title: "Image-Line · Optimizing FL Studio Performance"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/app_opt.htm"
  - title: "Image-Line · Tools menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/menu_tools.htm"
---

# Audio buffers and Smart Disable

1. Open `Options > Audio settings` (**F10 > Audio**). Choose the audio device. Change Buffer length on macOS or use Show ASIO panel for a Windows ASIO driver.

2. One buffer takes 1000 × samples / sample rate in milliseconds. Lower values reduce monitoring delay. Increase length if the underrun count rises during playback. Round-trip latency includes additional stages.

3. Enable multithreaded generator and Mixer processing for independent paths. A long serial effect chain still requires each stage to finish before its successor.

![128 samples → 2.67 ms at 48 kHz · 512 samples → 10.67 ms at 48 kHz · Smart Disable → Idle processing off](./assets/diagram.svg)

4. Enable Smart disable in Audio settings, then choose `Tools > Macros > Switch smart disable for all plugins`. The macro sets plugin flags. The global switch controls their operation.

5. If a delay tail cuts off or a tempo-synced effect restarts, clear Smart disable in that plugin’s wrapper menu. Other idle instruments can still suspend processing.
