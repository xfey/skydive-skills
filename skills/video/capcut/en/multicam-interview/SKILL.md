---
name: capcut-multicam-interview
title: "Multi-camera synchronization and angle switching"
description: "Create a multi-camera clip from audio or clip markers and switch video angles over a continuous audio track."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [multicam, Create multi-camera clip, sync, angles, switching]
sources:
  - title: "Multicam Editing Made Simple: Create Multi Camera Source Sequences"
    url: "https://www.capcut.com/resource/multicam-editing"
  - title: "How to Edit Multi Cam Sequences Easily on CapCut | Mac & PC · Junius Ong"
    url: "https://www.youtube.com/watch?v=1mBPWtozuaQ"
  - title: "剪映Capcut可以多機位剪輯了，教學奉上！剪下7.0新功能，多機位剪輯真的好用嗎？使用流程演示，問題分析。 · 虚空光影CosmosFilm"
    url: "https://www.youtube.com/watch?v=2y6pUs_awIM"
---

# Multi-camera synchronization and angle switching

**Audio** matches shared waveform detail. **First marker** aligns a manually chosen frame in each source, including clips without usable sound.

1. Select the camera files in **Media**, right-click **Create multi-camera clip** and choose **Audio**. In builds with a timeline command, select the camera clips there. Click **Create**.

2. To sync manually, select each source and press **M** on the same visible event. Remove earlier clip markers and choose **First marker** when creating the multi-camera clip.

![Angle switches above a continuous locked audio track](./assets/tracks.svg)

3. Place the result on the main track. For continuous external audio, align its waveform to the camera mix, mute the camera audio and lock the external track.

4. In the player enable **Multi-camera**. Choose a grid that fits the number of angles. Play and click an angle to record a switch at the playhead. Undo a mistimed switch with **Cmd+Z** (Windows **Ctrl+Z**) and replay the interval.
