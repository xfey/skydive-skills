---
name: obs-studio-multitrack-video
title: "Multitrack video bandwidth and encode limits"
description: "Budget simultaneous video renditions separately from audio tracks and platform transcoding."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Multitrack Video", "Maximum Streaming Bandwidth", "Maximum Video Tracks"]
sources:
  - title: "Transcodes / Transcoding"
    url: "https://obsproject.com/kb/transcodes-transcoding"
  - title: "Encoding Performance Troubleshooting"
    url: "https://obsproject.com/kb/encoding-performance-troubleshooting"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
---

# Multitrack video bandwidth and encode limits

A supported service can request several video qualities from OBS at once. Each local rendition needs encoding capacity and adds to upload traffic.

1. In `Settings > Stream` select a supporting provider and connect the account as required. Enable the provider’s multitrack option, such as Twitch Enhanced Broadcasting. Availability depends on service and hardware.

2. Keep `Maximum Streaming Bandwidth` and `Maximum Video Tracks` on `Auto` for service negotiation, or clear automatic selection to cap aggregate upload and rendition count separately.

3. For video rates of 6, 3 and 1 Mb/s, budget **10 Mb/s** before audio and overhead. These example rates illustrate the sum. The service determines actual layers.

![Three local video renditions sum to 10 Mb/s before overhead](./assets/diagram.svg)

4. Use `Docks > Stats` to distinguish encoding skips from network drops. Lower the track cap for encoder pressure or the aggregate bandwidth limit for upload pressure.

5. Audio columns in `Edit > Advanced Audio Properties` select sound mixes. Platform transcoding creates additional qualities remotely from an incoming feed and consumes no extra local encoder session.
