---
name: final-cut-pro-caption-generation
title: "Transcribe to Captions and styled subtitles"
description: "Choose timed text for delivery or connected titles for styled on-screen speech."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Transcribe to Captions", "Generate Captions", "SRT"]
sources:
  - title: "Apple · Create closed captions"
    url: "https://support.apple.com/guide/final-cut-pro/create-closed-captions-vere399dab5e/mac"
  - title: "Apple · Generate subtitles automatically"
    url: "https://support.apple.com/guide/final-cut-pro/generate-subtitles-automatically-verd6d52c4e8/mac"
  - title: "Apple · Convert closed captions to subtitles"
    url: "https://support.apple.com/guide/final-cut-pro/convert-closed-captions-to-subtitles-ver3a0f2a987/mac"
  - title: "Apple · Show or hide closed captions"
    url: "https://support.apple.com/guide/final-cut-pro/show-or-hide-closed-captions-ver4a54140fd/mac"
  - title: "Apple · Final Cut Pro 11.2 · Create captions"
    url: "https://support.apple.com/guide/final-cut-pro/create-captions-vere399dab5e/11.2/mac/15.6"
  - title: "Apple · Final Cut Pro release notes"
    url: "https://support.apple.com/en-us/102825"
---

# Transcribe to Captions and styled subtitles

Automatic transcription requires Apple silicon. Final Cut Pro 11 originally supported spoken US English on macOS Sequoia or later.

1. Select dialogue clips or a range. Press **⇧⌘C**. In version 11 this is `Edit > Captions > Transcribe to Captions`. Current versions use `Edit > Generate Captions > Closed Captions`.

2. Version 11 creates English iTT captions. In version 13 choose the spoken language and click Generate to create SRT captions above the timeline. Some languages require macOS 27 or later.

![Two transcription outputs · Spoken audio / Closed Captions / SRT sidecar / Subtitles / Connected titles](./assets/diagram.svg)

3. Double-click a caption to correct text. Drag an edge to adjust timing and inspect red items in `Index > Captions` for format errors.

4. From 12.3, `Generate Captions > Subtitles` (**⇧⌘S**) produces connected title clips with styling controls. This transcribes the selected language and does not translate the words.
