---
name: capcut-beat-marker-montage
title: "Automatic beat markers and frame-accurate cuts"
description: "Detect beats, add manual markers and align clip boundaries or internal frames without changing speed."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [beats, beat markers, montage, rhythm, snapping]
sources:
  - title: "How to Use Auto Beat Feature in CapCut PC | Beat Sync Video Editing | Capcut Tutorials Ep. 26 · Creative Suite Tutorials"
    url: "https://www.youtube.com/watch?v=GJJXYa2ktaI"
  - title: "极致音乐卡点视频教程：剪映自动踩点功能实操，治愈强迫症的踩点剪辑法 · 大东实战"
    url: "https://www.youtube.com/watch?v=1wt8LolU32E"
---

# Automatic beat markers and frame-accurate cuts

Frames per beat equal **timeline fps × 60 ÷ BPM**. At 120 BPM and 30 fps, one beat spans **15 frames**. Use the waveform for variable tempos.

1. Select the music. Open **Beats** in the timeline toolbar and run **Auto generate** (some versions show **Auto beats**). Start with the sparser set of dots.

2. Compare the dots with waveform onsets. Press **M** on the selected audio to mark missing accents. Choose the beats that will carry cuts and lock the audio track.

![Four beats divided into three shots](./assets/tracks.svg)

3. Enable **Auto snapping** and drag clip edges to the chosen markers. In a four-beat bar, a **2 + 1 + 1** pattern gives **30 / 15 / 15 frames** at this tempo and frame rate.

4. To advance an internal frame by four frames, trim four frames from the head, realign the clip start and extend its tail back to the original end marker. This requires four unused source frames at the end.
