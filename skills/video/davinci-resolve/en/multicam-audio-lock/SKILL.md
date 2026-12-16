---
name: davinci-resolve-multicam-audio-lock
title: "Multicam Angle Sync, video-only cuts and angle switching"
description: "Sync angles by sound, hold the best audio and replace camera cuts without splitting the mix."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [multicam, Angle Sync, live cutting, sound]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Editor’s Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Editors-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 42 · Multicam Editing"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# Multicam Angle Sync, video-only cuts and angle switching

The Multicam viewer targets video, audio or both. A cut creates a new edit point. Switching replaces the angle across the current segment.

1. In `Media Pool`, right-click the bin containing only the angles → `Create New Multicam Clip Using Selected Bin`. Set `Angle Sync > Sound`, `Channel > Automatic` and `Multicam Audio > Source Audio Channels`.
2. If audio lacks a unique transient, mark the same clap with **I** in each source and rebuild with `Angle Sync > In`. Edit the multicam clip into the timeline.

![Different camera start times align on the same clap](./assets/sync.svg)

3. On `Edit` (**Shift+4**) choose `Multicam` in the source viewer mode menu. Select the audio-only button, then **Option-click** (Windows **Alt-click**) the desired audio angle. Select the leftmost `Video` button.
4. Play and press **1**, **2**, **3** on the top row to cut angles. To replace one shot without an extra cut, park inside it and **Option-click** (Windows **Alt-click**) a different tile.

![Camera cuts change picture while the selected audio stays continuous](./assets/angles.svg)
