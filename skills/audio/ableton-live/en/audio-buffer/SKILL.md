---
name: ableton-live-audio-buffer
title: "Audio buffer size, sample rate and CPU load"
description: "Calculate processing time per buffer and distinguish it from round-trip monitoring latency."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Audio Settings", "Buffer Size", "Sample Rate", "CPU"]
sources:
  - title: "Ableton · Live 12 · First Steps"
    url: "https://www.ableton.com/en/live-manual/12/first-steps/"
  - title: "Ableton · Live 12 · Computer Audio Resources and Strategies"
    url: "https://www.ableton.com/en/live-manual/12/computer-audio-resources-and-strategies/"
  - title: "Ableton · Live 12 · Live Keyboard Shortcuts"
    url: "https://www.ableton.com/en/live-manual/12/live-keyboard-shortcuts/"
---

# Audio buffer size, sample rate and CPU load

Live’s CPU meter compares processing time with the time available to play one audio buffer.

1. Press **⌘,** (**Ctrl+,**) and open `Audio`. Select the audio interface before adjusting sample rate and buffer size. Some Windows ASIO drivers expose size in their own control panel.

2. One buffer lasts **1,000 × samples ÷ sample rate** milliseconds. At **48 kHz**, 128 samples give roughly **2.67 ms**.

3. Reduce the buffer for software monitoring. Increase it if processing overruns cause crackles. Input, output, converters and devices all contribute to round-trip latency.

![One buffer at 48 kHz](./assets/diagram.svg)

4. Doubling sample rate halves the time per fixed-size buffer and doubles the samples processed per second.

5. At **100%** the processing deadline is reached. Use the mixer’s per-track Performance Impact bars to locate expensive chains before freezing tracks.
