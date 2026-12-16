---
name: ableton-live-monitoring-latency
title: "Delay compensation and low-latency monitoring"
description: "Separate playback alignment, monitored input delay and the timing stored in recorded clips."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Delay Compensation", "Reduced Latency", "Keep Latency"]
sources:
  - title: "Ableton · Live 12 · Working with Instruments and Effects"
    url: "https://www.ableton.com/en/live-manual/12/working-with-instruments-and-effects/#device-delay-compensation"
  - title: "Ableton · Live 12 · Routing and I/O"
    url: "https://www.ableton.com/en/live-manual/12/routing-and-i-o/"
  - title: "Ableton · Live 12 · Mixing"
    url: "https://www.ableton.com/en/live-manual/12/mixing/"
---

# Delay compensation and low-latency monitoring

Device delay compensation aligns paths by delaying faster ones. The shortest monitored path can therefore feel slower in a complex Set.

1. Keep `Options > Delay Compensation` on for synchronized playback. Turning it off also disables Track Delay controls.

2. Enable `Options > Reduced Latency When Monitoring` with compensation on. It removes the extra alignment wait for input-monitored tracks.

3. A monitored track may now precede compensated returns. Its own lookahead devices and audio interface buffers still introduce delay.

![Relative timing of two paths](./assets/diagram.svg)

4. Use `In` or armed `Auto` for software monitoring. Right-click Monitor for `Keep Latency` to retain the timing heard through Live in the recording.

5. When listening directly through hardware, use `Off` to avoid a second monitored copy. Switch reduced latency off for aligned mix playback.
