---
name: audition-hardware-mapping
title: "Audio hardware, buffer latency and channel mapping"
description: "Set the driver and clock, estimate buffer delay and assign physical ports to channels."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Audio Hardware", "CoreAudio", "ASIO", "Audio Channel Mapping"]
sources:
  - title: "How to connect to audio hardware in Adobe Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/workspace-and-setup/connecting-audio-hardware.html"
  - title: "Routing and EQ controls in a multitrack session | Audition"
    url: "https://helpx.adobe.com/audition/desktop/mixing-multitrack-sessions/multitrack-routing-eq-controls.html"
  - title: "Learn and understand the default keyboard shortcuts | Audition"
    url: "https://helpx.adobe.com/audition/desktop/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# Audio hardware, buffer latency and channel mapping

Hardware settings define available ports. A multitrack input can override the default source.

1. Open `Adobe Audition > Settings > Audio Hardware` (Windows `Edit > Preferences > Audio Hardware`). Set **Device Class** to CoreAudio on Mac or ASIO or MME on Windows.

2. Set **Default Input**, **Default Output** and **Sample Rate**. Choose the device providing digital sync under **Clock**.

![Device Class · CoreAudio · ASIO · I/O buffer · 128 ÷ 48 kHz ≈ 2.67 ms · Channel mapping · L → 1     R → 2](./assets/diagram.svg)

3. For CoreAudio or ASIO, one **I/O Buffer Size** of 128 samples at 48 kHz adds about 2.67 ms per buffer. Round-trip monitoring includes both directions and driver delay.

4. Lower the buffer for live monitoring. Increase it if playback drops out. MME exposes **Latency** instead.

5. In **Audio Channel Mapping**, assign left and right outputs to interface ports. Use the track **Input** menu for a single mono port. **⌘⇧**-select (Ctrl+Shift) assigns across tracks.
