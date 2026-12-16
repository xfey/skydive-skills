---
name: obs-studio-multitrack-recording
title: "Six-track recording and isolated inputs"
description: "Build a full mix and separate microphone, desktop and call tracks for editing."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Tracks", "Advanced Audio Properties", "Recording", "MKV"]
sources:
  - title: "Multiple Audio Track Recording Guide"
    url: "https://obsproject.com/kb/multiple-audio-track-recording-guide"
  - title: "Standard Recording Output Guide"
    url: "https://obsproject.com/kb/standard-recording-output-guide"
---

# Six-track recording and isolated inputs

OBS uses two selections. The mixer assigns sources to track numbers and the recording output decides which numbered mixes enter the file.

1. In `Settings > Output` set `Output Mode` to `Advanced`. Open `Recording`, choose `Type > Standard` and select `Matroska Video (.mkv)` under `Recording Format`.

2. Enable tracks **1–4** in the recording panel. Under the audio tab set each track’s bitrate and name where supported. Tracks 5 and 6 remain available.

3. Open `Edit > Advanced Audio Properties`. In `Tracks` clear unwanted defaults. Assign mic to **1+2**, desktop to **1+3** and VoIP to **1+4**. Each column sums its checked rows.

![Track 1 mixes all inputs and tracks 2 through 4 isolate mic, desktop and VoIP](./assets/diagram.svg)

4. Keep VoIP out of the desktop capture by using different endpoints or per-app capture. Matrix checkboxes cannot separate sounds already mixed upstream.

5. Most players select one track at a time. Use track 1 for playback. In an editor mute track 1 when summing tracks 2–4 to avoid doubling the mix.
