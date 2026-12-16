---
name: obs-studio-custom-ffmpeg-output
title: "Custom FFmpeg output and codec mapping"
description: "Map recording tracks to a file or URL and distinguish muxer options from encoder settings."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Custom Output (FFmpeg)", "Container Format", "Keyframe interval (frames)", "SRT"]
sources:
  - title: "SRT Protocol Streaming Guide"
    url: "https://obsproject.com/kb/srt-protocol-streaming-guide"
  - title: "Audio/Video Formats Guide"
    url: "https://obsproject.com/kb/audio-video-formats-guide"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
---

# Custom FFmpeg output and codec mapping

Custom FFmpeg output occupies the recording path. The muxer combines encoded streams into the container expected by the destination.

1. In `Settings > Output` set `Output Mode` to `Advanced`. Open `Recording` and change `Type` to `Custom Output (FFmpeg)`. This replaces standard recording controls and disables `Replay Buffer`.

2. Set `FFmpeg Output Type` to `Output to File` for local storage or `Output to URL` for a network destination. Supply the corresponding path or endpoint. For an SRT receiver expecting MPEG-TS select mpegts in `Container Format`.

3. Select compatible `Video Encoder` and `Audio Encoder` entries. `Show all codecs (even if potentially incompatible)` expands the list without guaranteeing muxer or receiver support. Use `Disable Encoder` for a stream you intend to omit.

![Encoded video and numbered audio tracks enter one container for a file or URL](./assets/diagram.svg)

4. Choose `Audio Track` numbers routed in `Edit > Advanced Audio Properties`. Multiple tracks require support at both ends. `Keyframe interval (frames)` uses frames, so a 2 s interval at 30 fps is **60**.

5. Put container options in `Muxer Settings (if any)` and codec options in `Video Encoder Settings (if any)` or `Audio Encoder Settings (if any)`. Use `Controls > Start Recording` to start this output even for a URL.
