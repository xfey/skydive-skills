---
name: audition-surround-panner
title: "5.1 Track Panner and send placement"
description: "Position a mono or stereo source in a surround mix and pan a 5.1 send separately."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Track Panner", "5.1", "LFE", "Stereo Spread"]
sources:
  - title: "5.1 surround sound | Audition"
    url: "https://helpx.adobe.com/audition/desktop/video-and-surround-sound/5-1-surround-sound.html"
  - title: "How to connect to audio hardware in Adobe Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/workspace-and-setup/connecting-audio-hardware.html"
  - title: "Routing and EQ controls in a multitrack session | Audition"
    url: "https://helpx.adobe.com/audition/desktop/mixing-multitrack-sessions/multitrack-routing-eq-controls.html"
---

# 5.1 Track Panner and send placement

The Track Panner distributes sound among speaker positions. Audio Channel Mapping connects those positions to physical ports.

1. Create a **5.1** Multitrack Session. In **Audio Channel Mapping** assign L, R, C, LFE, Ls and Rs to the corresponding interface outputs.

2. Choose `Window > Track Panner` and select a mono or stereo track, or double-click its surround plot. Edit individual channels of an existing 5.1 file in Waveform.

![5.1 field · L · C · R · Ls · Rs · Radius 100% · Focused position · Radius 0% · Distributed signal](./assets/diagram.svg)

3. Drag in the plot. **Angle** sets direction (−90° left, +90° right). **Radius** moves from diffuse at 0% to focused at 100%.

4. Set **Stereo Spread** for channel separation. **Center** balances front-center against L/R. **LFE** controls subwoofer feed and **LFE Only** isolates that destination.

5. Choose a 5.1 bus in **Sends** and double-click the send’s own surround plot to position the return feed independently.
