---
name: obs-studio-application-audio-routing
title: "Global devices and application audio capture"
description: "Separate desktop, microphone and application signals without recording the same playback twice."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Global Audio Devices", "macOS Audio Capture", "Application Audio Capture (BETA)"]
sources:
  - title: "Application Audio Capture Guide"
    url: "https://obsproject.com/kb/application-audio-capture-guide"
  - title: "macOS Desktop Audio Capture Guide"
    url: "https://obsproject.com/kb/macos-desktop-audio-capture-guide"
  - title: "OBS Studio · win-wasapi · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/win-wasapi/data/locale/en-US.ini"
  - title: "OBS Studio · mac-capture · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/mac-capture/data/locale/en-US.ini"
---

# Global devices and application audio capture

Global devices persist across scene switches within a collection. Audio sources in a scene follow its activation and can be reused by reference.

1. Open `Settings > Audio > Global Audio Devices`. Assign `Mic/Auxiliary Audio` for an always-available mic or select `Disabled` and add the input in specific scenes. Avoid opening the same device both ways.

2. On macOS 13+ in OBS 30+, use + in `Sources` and add `macOS Audio Capture`. Under `Method` choose `Desktop Audio Capture` or `Application Audio Capture` and select the application.

3. On Windows 10 version 2004+ or 11, add `Application Audio Capture (BETA)` for WASAPI process capture. Select `Window` and `Window Match Priority`. For a combined input use `Capture Audio (BETA)` on a supported game or window source.

![The global microphone feeds scenes A and B while application audio feeds only B](./assets/diagram.svg)

4. Set `Desktop Audio` to `Disabled` when replacing its mix with individual applications. An app captured separately can still be present in the desktop mix.

5. On Linux route the application to a dedicated sink and select that device in `Audio Output Capture (PulseAudio)` where PulseAudio or its compatibility service is available.
