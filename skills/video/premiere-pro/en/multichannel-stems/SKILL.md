---
name: premiere-pro-multichannel-stems
title: "Multichannel Mix: Direct Output Assignment and Stereo Stems"
description: "Route tracks to separate stereo pairs, duplicate selected sources and preserve channel count at export."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["multichannel", "Direct Output Assignment", "stems", "Audio Track Mixer"]
sources:
  - title: "Assign audio to multiple stereo channels in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/advanced-audio-techniques/assign-multiple-audio-channels.html"
  - title: "Configure track output channel assignments in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/apply-audio-effects/pan-or-balance-an-adaptive-track.html"
  - title: "Export settings reference in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/export-files/overview-of-export-settings.html"
---

# Multichannel Mix: Direct Output Assignment and Stereo Stems

Sequence output routing determines what each file channel contains. Hardware mapping determines what the speakers reproduce.

1. Press **Cmd+N** (Windows **Ctrl+N**). In **New Sequence > Tracks** set **Mix** to **Multichannel**. Allocate two channels per stereo output pair.

2. Open **Audio Track Mixer** with **Shift+6**. On a mono or standard track click **Direct Output Assignment** in the output section.

3. In **Assign Stereo Pairs** check **1+2** on one track and **3+4** on another for isolated stems. Clear unwanted default assignments to prevent bleed.

![Four-channel output assignment](./assets/controls.svg)

4. Check both pairs to send one track to both outputs. For an adaptive track use the **Track Assignment** matrix to map individual source channels to mix channels.

5. Solo each input and read the Mix meters. Press **Cmd+M** (Windows **Ctrl+M**). Choose a multichannel-capable format and match **Audio > Channels** to the Mix count. An N-channel mix needs explicit stereo routing for a stereo deliverable.
