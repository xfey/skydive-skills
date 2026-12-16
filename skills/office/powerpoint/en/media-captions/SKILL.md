---
name: powerpoint-media-captions
title: "Closed caption tracks and playback language"
description: "Attach selectable timed text to an embedded video and distinguish it from live speech subtitles."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Closed Captions, WebVTT, Insert Captions, Playback]
sources:
  - title: "Add closed captions or subtitles to media in PowerPoint | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/add-closed-captions-or-subtitles-to-media-in-powerpoint"
  - title: "Present with real-time, automatic captions or subtitles in PowerPoint | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/present-with-real-time-automatic-captions-or-subtitles-in-powerpoint"
  - title: "Compress your media files | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/compress-your-media-files"
---

# Closed caption tracks and playback language

Select a locally embedded video and choose `Playback > Insert Captions > Insert Captions`. On recent Mac and Windows Microsoft 365 builds choose a WebVTT (`.vtt`) file.

1. A UTF-8 file begins with `WEBVTT`, a blank line, a time range such as `00:00:02.000 --> 00:00:04.500` and a caption on the next line. Separate cues with blank lines.

2. Include a language code before the extension, for example `clip.en.vtt` or `clip.zh-CN.vtt`. Repeat **Insert Captions** for each language. Switch tracks from the player’s **CC** menu.

![Insert Captions · Playback · CC](./assets/media-captions.svg)

3. To replace a track where only **Remove All Captions** is offered, remove the set and reinsert the required files. Retain originals because **Compress Media** can remove caption streams.

4. `Slide Show > Subtitle Settings` instead uses live microphone speech. Choose the spoken language, subtitle language and position there. These settings do not create a video caption file.
