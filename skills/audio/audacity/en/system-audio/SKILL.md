---
name: audacity-system-audio
title: "System audio and loopback routing"
description: "Route desktop output into Audacity through WASAPI, a Core Audio virtual device or a Linux monitor source."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Core Audio", "Windows WASAPI", "PipeWire", "PulseAudio"]
sources:
  - title: "Audacity Manual · Tutorial - Recording Computer Playback on Mac"
    url: "https://manual.audacityteam.org/man/tutorial_recording_computer_playback_on_mac.html"
  - title: "Audacity Manual · Tutorial - Recording Computer Playback on Windows"
    url: "https://manual.audacityteam.org/man/tutorial_recording_computer_playback_on_windows.html"
  - title: "Audacity Manual · Tutorial - Recording Computer Playback on Linux"
    url: "https://manual.audacityteam.org/man/tutorial_recording_computer_playback_on_linux.html"
  - title: "Audacity Support · Recording desktop audio"
    url: "https://support.audacityteam.org/basics/recording-desktop-audio"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# System audio and loopback routing

Capture the endpoint the application actually plays through. A microphone input captures the room instead.

1. Turn off `Transport > Transport Options > Enable audible input monitoring` to break the feedback path. Choose the audio backend under `Audio Setup > Host`.

2. **macOS** — With Core Audio, route system output to a virtual device such as BlackHole. For simultaneous listening include it and the speakers in a multi-output device.

3. Choose the virtual device itself under `Audio Setup > Recording Device`. Match its rate to the output device.

![Core Audio Virtual input · Windows WASAPI Endpoint loopback · PulseAudio / PipeWire Sink monitor](./assets/diagram.svg)

4. **Windows** — Select Windows WASAPI and the (loopback) input matching the playing endpoint. Start playback first because idle endpoints can stall capture.

5. **Linux** — With PulseAudio or PipeWire’s PulseAudio compatibility service, record via pulse/default. In pavucontrol route the active Audacity recording stream to the output sink’s monitor.
