---
name: premiere-pro-multicam-interview
title: "Switch interview angles while keeping one microphone live"
description: "Sync cameras by shared audio, record live angle cuts and roll late switches without changing the dialogue."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["multicam", "waveform sync", "interview", "rolling edit"]
sources:
  - title: "Create multi-camera source sequences in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/set-up-multi-camera-sequences-for-editing/create-a-multi-camera-source-sequence.html"
  - title: "Create and edit multi-camera sequences in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/set-up-multi-camera-sequences-for-editing/create-and-edit-a-multi-camera-target-sequence.html"
  - title: "How to Edit and Color Grade Multi-Camera Video Edits in Adobe Premiere Pro — Premiere Gal"
    url: "https://premieregal.com/blog/2020/1/28/how-to-color-grade-multi-camera-video-edits-in-adobe-premiere-pro"
  - title: "PR2022剪辑与包装教程-我要自学网"
    url: "https://www.51zxw.net/List.aspx?cid=1020"
---

# Switch interview angles while keeping one microphone live

Camera 1 carries the lavalier. Camera 2 has scratch audio that can supply sync even though it will stay muted.

1. Select both takes in **Project**. Choose **Clip > Create Multi-Camera Source Sequence** and sync by **Audio** on the channel with the shared clap. For jam-synced cameras choose **Timecode**.
2. Choose **Camera 1** under audio sequence settings. Open the resulting source sequence in the timeline to confirm the live track is the lav and both clap frames coincide.

![Align the common clap](./assets/sync.svg)

3. Right-click the multicam source in **Project** and choose **New Sequence from Clip**. In **Program Monitor > Button Editor (+)** add and enable **Toggle Multi-Camera View**.
4. Play with **Space**. Tap **1** or **2** on the main keyboard at each change of speaker. Stop to see the cuts on the target sequence.
5. To replace one angle, pause, select its segment and click another camera. To move the switch six frames earlier, press **N** and roll the video edit left six frames.

![Roll the angle cut six frames earlier](./assets/angle-roll.svg)
