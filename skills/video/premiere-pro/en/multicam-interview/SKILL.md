---
name: premiere-pro-multicam-interview
title: "Multi-Camera Sequences: Synchronization, Audio Routing and Angle Cuts"
description: "Synchronize source clips, choose which audio follows angle changes and refine cuts in a target sequence."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["multicam", "waveform sync", "switch audio", "rolling edit"]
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

# Multi-Camera Sequences: Synchronization, Audio Routing and Angle Cuts

The source sequence aligns cameras. The target sequence stores the selected angle and edit points.

1. In **Project** select source clips and choose **Clip > Create Multi-Camera Source Sequence**. Sync by **Audio** on a shared waveform, **Timecode** for synchronized clocks or **In Points** for manually marked frames.

2. In audio settings, **Camera 1** keeps the first angle’s sound, **All Cameras** includes all inputs and **Switch Audio** lets sound follow video switches.

![Common waveform as a sync point](./assets/sync.svg)

3. Right-click the multicam source in **Project** and choose **New Sequence from Clip**. In **Program Monitor > Button Editor (+)** add and enable **Toggle Multi-Camera View**.

4. Play using **Space** and press angle numbers on the main keyboard to record live switches. Stop playback to display the resulting edits.

5. When paused, select a segment and click an angle to replace it. Use **Rolling Edit** (**N**) on the boundary to retime the switch without changing sequence length.

![Rolling an angle cut over continuous audio](./assets/angle-roll.svg)
