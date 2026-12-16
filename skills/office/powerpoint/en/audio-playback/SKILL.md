---
name: powerpoint-audio-playback
title: "Audio across slides, trim points and fades"
description: "Control when a soundtrack starts, how far it continues and which portion of the clip plays."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Playback, Play in Background, Trim Audio, Fade In, Loop]
sources:
  - title: "Add or delete audio in your PowerPoint presentation | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/training/add-or-delete-audio-in-your-powerpoint-presentation"
  - title: "Play music across multiple slides in your slide show in PowerPoint | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/play-music-across-multiple-slides-in-your-slide-show-in-powerpoint"
  - title: "Trim a video, music clip, or sound clip in PowerPoint | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/trim-a-video-music-clip-or-sound-clip-in-powerpoint"
---

# Audio across slides, trim points and fades

Insert an audio file on its first slide with `Insert > Audio`. Select the speaker icon and use `Playback > Play in Background` for automatic playback across slides.

1. For manual control, set **Start** and **Play Across Slides** separately. **Loop until Stopped** repeats a short clip. **Hide During Show** hides the icon, so use an automatic or sequence start.

2. Choose **Trim Audio**. Drag green and red handles or edit start and end times. The playable length is end minus start. A trim changes playback boundaries in the presentation.

![Trim Audio · Fade In · Fade Out](./assets/audio-playback.svg)

3. Set **Fade In** and **Fade Out** in seconds against the trimmed endpoints. Keep their sum below the clip length for a full-volume middle interval.

4. On Windows, open the audio row in `Animation Pane > Effect Options > Stop playing > After` to set a slide count including the starting slide. If absent on Mac, trim to the rehearsed duration.
