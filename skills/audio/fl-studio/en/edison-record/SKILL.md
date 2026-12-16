---
name: fl-studio-edison-record
title: "Edison recording, markers and transfers"
description: "Trigger recording by level or transport, mark ranges and drag selections to clips or samplers."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Edison", "On input", "On play", "Regions"]
sources:
  - title: "Image-Line · Edison - Recording options"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Edison_2.htm"
  - title: "Image-Line · Edison - Menu buttons"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Edison_3.htm"
  - title: "Image-Line · Edison"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Edison.htm"
---

# Edison recording, markers and transfers

1. Open the Mixer (**F9**) and choose `Effect slot > Edison` on the recording insert. Choose the interface input. Edison captures the signal at its slot, including effects above it.

2. Select Now and click Edison’s Record button to start immediately. For On input, drag vertically on the peak meter to set the trigger threshold before arming.

3. On input starts once the threshold is crossed. Input pauses during silence. On play waits for host playback and places markers on transport starts and loop returns.

![On input → Threshold crossing · On play → Loop markers · Region → Transfer selection](./assets/diagram.svg)

4. Stop recording and drag over the waveform. Press **M** for a marker at selection start or **⌥M** (**Alt+M**) for a region with both boundaries.

5. Drag `Drag / copy sample` to a Playlist row or a Sampler Channel. **⇧C** sends the selection to Playlist as an Audio Clip. With no selection it sends the full recording.
