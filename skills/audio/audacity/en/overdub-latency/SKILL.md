---
name: audacity-overdub-latency
title: "Overdub monitoring and latency compensation"
description: "Measure the offset between a reference click and a recorded return and correct new overdubs."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Latency compensation", "Audible input monitoring", "Buffer length"]
sources:
  - title: "Audacity Manual · Audio Settings Preferences"
    url: "https://manual.audacityteam.org/man/audio_settings_preferences.html"
  - title: "Audacity Manual · Transport Menu: Transport Options"
    url: "https://manual.audacityteam.org/man/transport_menu_transport_options.html"
  - title: "Audacity Support · Latency Compensation"
    url: "https://support.audacityteam.org/troubleshooting/solving-recording-problems/latency-compensation"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Overdub monitoring and latency compensation

Compensation shifts recorded material on the timeline. A delayed headphone return needs a different monitoring path.

1. Under `Transport > Transport Options`, enable `Hear other tracks during recording`. Leave `Enable audible input monitoring` off when using direct interface monitoring.

2. Open `Audio Setup > Audio Settings`. Set `Latency compensation` to 0 ms. Keep a stable `Buffer length` during measurement.

3. Use `Generate > Rhythm Track`. Put a microphone near the output, return to the start and press **⇧R** (**Shift+R**) to record on a new track with default settings.

![Reference 0 ms · Recorded return +84 ms · Compensated −84 ms](./assets/diagram.svg)

4. Zoom in and drag between corresponding attacks. Read the selection length. If the return is 0.084 s late, enter **−84 ms**.

5. Record another pass. Subtract any remaining delay from the current setting. Recalibrate after changing devices or buffer size.
