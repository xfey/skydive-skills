---
name: obs-studio-hybrid-mp4-remux
title: "Hybrid MP4 and MKV remuxing"
description: "Choose a recoverable recording path and produce an MP4 without re-encoding the video."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Hybrid MP4 (.mp4)", "MKV", "Remux Recordings"]
sources:
  - title: "Hybrid MP4 & Hybrid MOV Formats"
    url: "https://obsproject.com/kb/hybrid-mp4"
  - title: "Standard Recording Output Guide"
    url: "https://obsproject.com/kb/standard-recording-output-guide"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
  - title: "OBS Studio 31.0 · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/31.0.0/UI/data/locale/en-US.ini"
---

# Hybrid MP4 and MKV remuxing

Hybrid MP4 finalizes one file in place. MKV followed by remuxing retains the original and writes a second container with the same encoded streams.

1. In `Settings > Output` find `Recording Format`. In `Advanced` mode open `Recording` and choose `Standard` first. For broad compatibility start with H.264 video and AAC audio.

2. OBS 30.2 introduced Hybrid MP4. OBS 31 labels it `Hybrid MP4 [BETA] (.mp4)` and newer builds use `Hybrid MP4 (.mp4)`. During capture it writes fragments. A normal stop adds indexing for conventional MP4 readers.

3. An interrupted hybrid recording may retain readable fragments. Conventional `MPEG-4 (.mp4)` depends on successful finalization and can be unusable after interruption.

![Hybrid finalization produces one MP4 while remuxing also retains the MKV](./assets/diagram.svg)

4. For separate originals choose `Matroska Video (.mkv)`. In `Settings > Advanced > Recording` enable `Automatically remux to mp4` for automatic conversion after stopping. Allow space for both files.

5. For existing files open `File > Remux Recordings`, drop MKVs into `OBS Recording`, check `Target File` and press `Remux`. A codec unsupported by the editor remains unsupported after remuxing.
