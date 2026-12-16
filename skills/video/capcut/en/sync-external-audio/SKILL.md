---
name: capcut-sync-external-audio
title: "External audio synchronization and drift correction"
description: "Align external audio by waveform and correct constant or cumulative timing offsets separately."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [Sync video and audio, WAV, drift, waveform, dual system]
sources:
  - title: "How to Sync Audio and Video: 7 Easy Solutions You Should Know"
    url: "https://www.capcut.com/resource/how-to-sync-audio-and-video"
  - title: "How to Auto Sync Video and Audio in CapCut PC · CapCut How To"
    url: "https://www.youtube.com/watch?v=wsWThmxUfi0"
  - title: "【剪映专业版2023】强大的剪映\"视音频对齐\"功能，极大提高了多机位/分镜拍摄后期制作的效率。同样适用单机位+独立录音的解决方案。 · 老胡油管研究院"
    url: "https://www.youtube.com/watch?v=mCpI5H__k4Y"
---

# External audio synchronization and drift correction

Compare matching transients near both ends. An equal offset calls for a single move. A growing offset calls for corrections at multiple points.

1. Put the camera clip and WAV on separate tracks with their scratch and recorder waveforms visible. Select both and right-click **Sync video and audio**.

2. Zoom in and compare the rising edges of both waveforms at the start and end. For a constant offset, disable **Auto snapping** and drag the WAV until both pairs align.

![Cumulative audio offsets at three pauses](./assets/tracks.svg)

3. If the audio ends three frames late, split only the WAV with **Cmd+B** (Windows **Ctrl+B**) at pauses near each additional frame of lag. Move the later sections earlier by **1, 2 and 3 frames** respectively, trimming silence where the ends overlap.

4. Mute the camera recording with **Volume**. Check the joins, then select the picture and corrected audio and right-click **Group** to move them together.
