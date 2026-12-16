---
name: obs-studio-twitch-vod-track
title: "Twitch live and VOD mixes"
description: "Route a complete live mix and a different archive mix without changing local recording tracks."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Twitch VOD Track", "Streaming", "Tracks"]
sources:
  - title: "Twitch VOD Track Guide"
    url: "https://obsproject.com/kb/twitch-vod-track-guide"
  - title: "Multiple Audio Track Recording Guide"
    url: "https://obsproject.com/kb/multiple-audio-track-recording-guide"
---

# Twitch live and VOD mixes

Twitch can receive a second complete audio mix for the archive. Every sound wanted in the archive must enter that mix.

1. Choose Twitch in `Settings > Stream`. In `Settings > Output` choose `Advanced` for `Output Mode` and open `Streaming`. The VOD option depends on the service and output configuration.

2. Set `Audio Track` to **1**. Enable `Twitch VOD Track` and select **2**. The live and archive selectors need different numbers.

3. Open `Edit > Advanced Audio Properties` and edit `Tracks`. Check **1 and 2** for speech and shared application sound. Check **1 alone** for a live-only source.

![Speech goes to all three mixes while the live-only input stays on track 1](./assets/diagram.svg)

4. A desktop mix containing the live-only source will leak it to track 2. Capture applications separately to keep the archive independent.

5. Local `Recording` has its own track selection. To keep an isolated mic file track, also check **3** on the mic row and enable track 3 for recording.
