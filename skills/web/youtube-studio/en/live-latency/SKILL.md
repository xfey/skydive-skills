---
name: yt-studio-live-latency
title: "Stream latency, DVR and automatic start or stop"
description: "Balance interaction delay, buffering and playback controls before starting the encoder."
app: youtube-studio
app_name: "YouTube Studio"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Stream latency", "DVR", "Auto-start", "Auto-stop"]
sources:
  - title: "YouTube Help · Manage live stream settings"
    url: "https://support.google.com/youtube/answer/9854503?hl=en"
  - title: "YouTube Help · Live streaming latency"
    url: "https://support.google.com/youtube/answer/7444635?hl=en"
  - title: "YouTube Help · Live DVR"
    url: "https://support.google.com/youtube/answer/9296823?hl=en"
---

# Stream latency, DVR and automatic start or stop

**Create → Go live → Stream → Stream settings**

- Open the intended encoder event before sending video. Set **Stream latency** before going live. Webcam streaming may not expose the same controls.

- Choose **Normal latency** for playback stability or 4K. Choose **Low latency** for occasional questions, typically under ten seconds for most viewers.

- Choose **Ultra low latency** for fast interaction, typically under five seconds. Buffering risk rises. Low and ultra low do not support 4K.

![Normal → Quality · 4K · Low → Usually under 10 s · Ultra low → Usually under 5 s](./assets/diagram.svg)

- Turn on **Enable DVR** for pause, rewind and resume. Returning to the live edge catches up to the event. Long broadcasts may have a limited rewind window.

- **Auto-start** begins the broadcast when the encoder sends the feed. Leave it off to check a preview first. **Auto-stop** ties the end to stopping the encoder.

- **Reuse settings** copies both switches. Recheck them before a rehearsal so a test signal cannot accidentally start the scheduled broadcast.
