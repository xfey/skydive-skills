---
name: obs-studio-replay-buffer
title: "Replay Buffer duration and instant saves"
description: "Size the rolling memory window and save the preceding interval without stopping the buffer."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Replay Buffer", "Maximum Replay Time", "Save Replay"]
sources:
  - title: "Standard Recording Output Guide"
    url: "https://obsproject.com/kb/standard-recording-output-guide"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
---

# Replay Buffer duration and instant saves

The replay buffer keeps recently encoded packets in RAM. Saving writes the available past interval and buffering continues.

1. Open `Settings > Output`. In `Advanced` choose standard `Recording` and open `Replay Buffer`. Check `Enable Replay Buffer`. `Custom Output (FFmpeg)` disables this feature.

2. Set `Maximum Replay Time`, for example 30 s. Where `Maximum Memory` is available, allow for bitrate spikes. Whichever limit is reached first constrains retained history.

3. Estimate payload MB as **combined Mb/s × seconds / 8**. At 20 Mb/s, 30 s consumes about 75 MB plus overhead. Variable bitrate and keyframe spacing affect saved duration.

![The most recent 30 seconds occupy about 75 MB at 20 Mb/s](./assets/diagram.svg)

4. Bind `Save Replay` in `Settings > Hotkeys`. Click `Controls > Start Replay Buffer` before the event. Trigger the shortcut after it ends. A newly started buffer contains only time already captured.

5. Files use the recording destination. `Settings > General > Automatically start replay buffer when streaming` starts buffering with the stream. Save the desired interval before `Stop Replay Buffer` discards unsaved history.
