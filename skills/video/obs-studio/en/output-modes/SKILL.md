---
name: obs-studio-output-modes
title: "Simple and Advanced output modes"
description: "Choose shared stream encoding or independent recording quality and track settings."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Output Mode", "Simple", "Advanced", "Recording Quality"]
sources:
  - title: "Standard Recording Output Guide"
    url: "https://obsproject.com/kb/standard-recording-output-guide"
  - title: "Advanced Recording Settings Guide"
    url: "https://obsproject.com/kb/advanced-recording-settings-guide"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
---

# Simple and Advanced output modes

In `Settings > Output` the `Output Mode` selector changes how OBS exposes encoding, recording and track controls. Stop active outputs to unlock unavailable fields.

1. Choose `Simple` to set `Video Bitrate`, `Audio Bitrate` and an available encoder for streaming. Set `Recording Path` and `Recording Format` separately for files.

2. Under `Recording Quality` choose `Same as stream` to reuse the streaming encode. `High Quality, Medium File Size` or `Indistinguishable Quality, Large File Size` lets local quality exceed the stream budget and may require a second encode.

3. Choose `Advanced` for separate `Streaming` and `Recording` tabs. In the latter set `Type` to `Standard` and select `(Use stream encoder)` or an independent `Video Encoder`.

![A shared stream encode and a separate recording encoder](./assets/diagram.svg)

4. Use the recording track checkboxes for the file and the streaming track selector for the live feed. In `Audio` configure audio bitrates per track.

5. For coupled operation enable `Settings > General > Automatically record when streaming`. `Keep recording when stream stops` determines whether ending the broadcast also ends recording.
