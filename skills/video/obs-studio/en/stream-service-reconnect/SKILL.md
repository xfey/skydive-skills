---
name: obs-studio-stream-service-reconnect
title: "Stream servers, delay and reconnection"
description: "Configure a service or custom ingest endpoint and distinguish delayed delivery from reconnect timing."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Stream", "Server", "Stream Delay", "Automatically Reconnect"]
sources:
  - title: "Stream Connection Troubleshooting"
    url: "https://obsproject.com/kb/stream-connection-troubleshooting"
  - title: "SRT Protocol Streaming Guide"
    url: "https://obsproject.com/kb/srt-protocol-streaming-guide"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
---

# Stream servers, delay and reconnection

The Stream page selects the destination. Output settings describe the encoded signal, while Advanced settings govern buffering and reconnect attempts.

1. In `Settings > Stream` choose `Service`. With a supported provider use `Connect Account (recommended)` or `Use Stream Key`. Choose a nearby `Server` or use automatic selection when offered.

2. For custom RTMP choose `Custom...`. Put the ingest URL in `Server` and its stream identifier in `Stream Key`. Use `Use authentication` only when separate credentials are required.

3. In `Settings > Output` match the service’s codec, video bitrate and keyframe interval. Leave room above the combined audio and video rate for protocol overhead.

![Encoded video passes through a delay buffer before the server connection](./assets/diagram.svg)

4. In `Settings > Advanced` enable `Stream Delay` and set `Duration` to hold encoded data before transmission. A 10 Mb/s stream delayed 20 s needs roughly 25 MB of payload memory.

5. Under `Automatically Reconnect` set `Retry Delay` and `Maximum Retries`. `Preserve cutoff point (increase delay) when reconnecting` preserves buffered continuity across reconnects at the cost of extra delay. Retry spacing only controls connection attempts.
