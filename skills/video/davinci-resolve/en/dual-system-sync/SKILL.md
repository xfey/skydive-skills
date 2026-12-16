---
name: davinci-resolve-dual-system-sync
title: "Auto Sync Audio and mono channel mapping"
description: "Sync by waveform or timecode, retain embedded audio and map a linked recorder channel to mono."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [dual system, waveform sync, channel mapping, mono]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Editor’s Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Editors-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · Syncing Audio and Video"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# Auto Sync Audio and mono channel mapping

**Auto Sync Audio** links sound to the source clip. With embedded channels retained, linked channels follow them in the source list.

1. On `Media` (**Shift+2**) right-click the WAV → `Clip Attributes > Audio`. Read the channel order and identify the required mono input.
2. Select video and audio in the Media Pool, right-click → `Auto Sync Audio`. Use `Timecode` for matching clocks or `Waveform` for common audio. Enable `Retain embedded audio` and `Retain video metadata`.

![Scratch and recorder waveforms align on a shared transient](./assets/wav.svg)

3. Check `Synced Audio` in list view. If one take fails, retry only that pair and set `Use channel number` to the track carrying the slate clearly.
4. For synced clips with matching layouts open `Inspector > File > Audio Configuration`. Enable only the mono source required. Two embedded channels plus WAV input **4** gives source **6**.
5. For a stereo assignment instead, map left and right separately in `Clip Attributes > Audio`. Duplicating a delayed scratch track alongside the synced channel causes comb filtering.

![WAV channel four follows two embedded channels as mono input six](./assets/channels.svg)
