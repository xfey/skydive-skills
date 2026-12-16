---
name: logic-pro-low-latency-monitoring
title: "Low Latency Monitoring and buffer size"
description: "Control interface buffering and identify plug-ins and sends bypassed during recording."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Low Latency Monitoring Mode", "I/O Buffer Size", "Low Latency Safe"]
sources:
  - title: "Apple · Logic Pro · Work with plug-in latencies"
    url: "https://support.apple.com/guide/logicpro/work-with-plug-in-latencies-lgcpe11997ba/mac"
  - title: "Apple · Logic Pro · Audio Devices settings"
    url: "https://support.apple.com/guide/logicpro/audio-devices-settings-lgcpbb81aca5/mac"
---

# Low Latency Monitoring and buffer size

Buffer size affects input and output timing. Low Latency Monitoring Mode limits added plug-in delay on focused instrument and record-enabled paths.

1. Open `Logic Pro > Settings > Audio > Devices > I/O Buffer Size`. At 48 kHz a 128-sample buffer takes 2.67 ms per buffer. Round-trip latency also includes conversion and driver overhead.

2. Lower the buffer for live response or raise it for more processing time per block. For direct interface monitoring, avoid a second delayed copy through software monitoring.

3. Under `Audio > General` enable `Low Latency Monitoring Mode` and set `Limit` up to 30 ms. It measures the accumulated plug-in path delay.

![One buffer at 48 kHz](./assets/diagram.svg)

4. During playback, gray slots with orange labels indicate bypassed processing. Sends on affected channels are disabled. Click the needed cue send slot and select `Low Latency Safe`.

5. Disable the mode to hear the full mix path. It is inactive during project bounce. `Compensation > All` aligns aux and output paths for playback.
