---
name: obs-studio-audio-monitoring
title: "Audio monitoring and output paths"
description: "Send a source to headphones, output tracks or both while avoiding a desktop capture loop."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Audio Monitoring", "Monitoring Device", "Monitor and Output"]
sources:
  - title: "Audio Mixer Guide"
    url: "https://obsproject.com/kb/audio-mixer-guide"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
  - title: "OBS Studio 31.0 · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/31.0.0/UI/data/locale/en-US.ini"
---

# Audio monitoring and output paths

Monitoring creates a local listening path. Output routing sends a source to the selected recording or streaming tracks.

1. In `Settings > Audio` select `Monitoring Device`, ideally a headphone endpoint outside desktop capture. Open `Edit > Advanced Audio Properties` and find `Audio Monitoring`.

2. `Monitor Off` keeps the source on assigned output tracks with no local OBS return. Use it when already hearing the original device.

3. `Monitor Only (mute output)` sends only to the listening device. Even checked tracks receive no direct signal from this source.

![Headphone and output routing for each of the three monitoring modes](./assets/diagram.svg)

4. OBS 31 calls the dual path `Monitor and Output`. Newer panels use `Monitoring Enabled`. The signal goes to the monitor and to the checked `Tracks`.

5. If `Desktop Audio` records that listening device, it can pick up the return as a second signal, even in monitor-only mode. Isolate the endpoint or capture individual apps.
