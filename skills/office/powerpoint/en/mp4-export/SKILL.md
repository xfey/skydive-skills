---
name: powerpoint-mp4-export
title: "MP4 export quality, narration and slide durations"
description: "Render a linear movie using per-slide recorded timings or a fixed interval."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [MP4, Create a Video, Export, Recorded Timings]
sources:
  - title: "Save a presentation as a movie file or MP4 in PowerPoint for Mac | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/save-a-presentation-as-a-movie-file-or-mp4-in-powerpoint-for-mac"
  - title: "Turn your presentation into a video | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/turn-your-presentation-into-a-video"
  - title: "Record a slide show with narration and slide timings | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/training/record-a-slide-show-with-narration-and-slide-timings"
---

# MP4 export quality, narration and slide durations

On Mac choose `File > Export > File Format > MP4`. On Windows use `File > Export > Create a Video` and choose **MPEG-4 Video** when saving.

1. Choose **Quality** on Mac or a resolution on Windows. For 16:9 slides Full HD is 1920 × 1080 and Ultra HD is 3840 × 2160 where available. Twice the width means four times the pixels per frame.

2. Select **Use Recorded Timings and Narrations** for synchronized narration. **Seconds spent on each slide** supplies a fallback for slides without timings.

![Recorded Timings · Default interval · MP4](./assets/mp4-export.svg)

3. Without recorded timings use the interval for every slide. A movie has no clickable triggers or branching navigation. Convert interactive steps into timed animations or successive slides.

4. Mac movie export can omit embedded media other than recorded narration and render effects differently. On Windows older linked media may be skipped. Inspect a rendered segment containing each required playback type.
