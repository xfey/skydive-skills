---
name: obs-studio-media-vlc-playback
title: "Media playback and VLC playlist visibility"
description: "Choose between restart, pause and continuous playback when a source leaves the active scene."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Media Source", "VLC Video Source", "Visibility behavior"]
sources:
  - title: "Media Sources"
    url: "https://obsproject.com/kb/media-sources"
  - title: "OBS Studio · obs-ffmpeg · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-ffmpeg/data/locale/en-US.ini"
  - title: "OBS Studio · vlc-video · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/vlc-video/data/locale/en-US.ini"
  - title: "OBS Studio 31.0 · obs-ffmpeg · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/31.0.0/plugins/obs-ffmpeg/data/locale/en-US.ini"
  - title: "OBS Studio 31.0 · vlc-video · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/31.0.0/plugins/vlc-video/data/locale/en-US.ini"
---

# Media playback and VLC playlist visibility

Use the + in `Sources`. OBS 31 lists `Media Source` and `VLC Video Source`. Newer builds shorten these to `Media` and `VLC Video`.

1. For a single clip select `Local File` and browse to the file. Clear it for a network `Input`. A larger `Network Buffering` absorbs jitter at the cost of latency.

2. `Loop` repeats the clip. For one pass disable it and enable `Show nothing when playback ends` to reveal the layer below instead of holding the final frame.

3. `Restart playback when source becomes active` cues the start on reactivation. `Close file when inactive` releases resources but reopening can delay the first frame. Another active reference can prevent deactivation.

![After hiding at frame 3 the three modes return at frames 1, 4 and 7](./assets/diagram.svg)

4. For multiple clips install VLC matching the OBS architecture and restart OBS. Add entries to `Playlist`, then set `Loop Playlist` and `Shuffle Playlist` independently.

5. Under `Visibility behavior` choose `Stop when not visible, restart when visible` for a fresh cue, `Pause when not visible, unpause when visible` to resume at the same frame, or `Always play even when not visible` to keep elapsed time advancing.
