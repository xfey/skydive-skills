---
name: powerpoint-media-compression
title: "Compress Media and retained playback tracks"
description: "Choose a video quality tier and account for trimmed data, alternate audio and embedded subtitles."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Compress Media, Full HD, Trim Video, H.264, AAC]
sources:
  - title: "Compress your media files | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/compress-your-media-files"
  - title: "Trim a video, music clip, or sound clip in PowerPoint | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/trim-a-video-music-clip-or-sound-clip-in-powerpoint"
  - title: "Insert and play a video file from your computer | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/insert-and-play-a-video-file-from-your-computer"
---

# Compress Media and retained playback tracks

On Windows open `File > Info > Media Size and Performance > Compress Media`. This processes embedded recordings and clips. External links do not store the source movie in the presentation.

1. Choose **Full HD (1080p)**, **HD (720p)** or **Standard (480p)**. At 16:9 these correspond to 1920, 1280 and about 854 pixels across. Lower tiers discard more detail.

2. `Playback > Trim Video` limits the played interval. Compressing afterward can discard trimmed portions. The progress dialog reports size savings per item.

![Full HD (1080p) · HD (720p) · Standard (480p)](./assets/media-compression.svg)

3. Compression removes embedded subtitles and alternate audio tracks. Keep a source copy if those streams matter. Before closing, use **Compress Media > Undo** where available to restore the originals.

4. Mac has no **Compress Media** command. Prepare a smaller H.264 video with AAC audio outside PowerPoint, then use `Video Format > Change Video` where available or reinsert the file.
