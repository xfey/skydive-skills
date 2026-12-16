---
name: premiere-pro-caption-track-styling
title: "Caption Tracks: Segmentation, Track Styles and Export Options"
description: "Set caption length and gaps, reuse a track style and choose between burned-in captions and SRT sidecars."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["captions", "track style", "SRT", "burn-in", "Speech to Text"]
sources:
  - title: "Auto transcribe video using Speech to Text in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-captions/auto-transcribe-video-using-speech-to-text.html"
  - title: "Create captions in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-captions/create-captions.html"
  - title: "Create and customize caption styles in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-captions/create-styles-for-captions.html"
  - title: "Export settings reference in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/export-files/overview-of-export-settings.html"
  - title: "Export caption tracks in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/export-files/export-caption-tracks.html"
  - title: "New Captioning Workflow in Adobe Premiere Pro 2021 v. 15.0 — Premiere Gal"
    url: "https://premieregal.com/blog/2021/3/12/new-captioning-workflow-in-adobe-premiere-pro-2021-v-150"
  - title: "Create single word captions in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-captions/create-single-word-captions.html"
---

# Caption Tracks: Segmentation, Track Styles and Export Options

The transcript supplies timed words. Caption segments have independent text, timing and appearance after creation.

1. Open **Window > Text** and select **Transcript**. If empty, use the panel menu **Generate static transcript** for the finished sequence, choose the spoken language and **Transcribe**.

2. Choose **Captions > Create captions from transcript**. Set maximum characters, minimum duration, frame gap and one or two lines. For one cue per word, choose **Captioning Preferences > Layout > Single Word** where available. Click **Create captions**.

![Two timed segments separated by a frame gap](./assets/breaks.svg)

3. Split or merge segments in **Text > Captions** to change cue boundaries. Drag an edge on the caption track to trim timing. A line break keeps both lines in one cue.

4. Select a caption and open **Properties > Appearance**. For 1080p try white **Fill** and a 3 px dark **Stroke**. Set bottom center in **Align and Transform**, then **Track Style > Create Style > Save to Project**.

5. Press **Cmd+M** (Windows **Ctrl+M**). In **Captions > Export Options**, **Burn Captions Into Video** renders the style into pixels. **Create Sidecar File > File Format > .srt** carries text and timing with limited styling.

![Sidecar and burned-in output](./assets/before-after.png)
