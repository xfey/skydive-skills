---
name: premiere-pro-caption-track-styling
title: "Style a subtitle track and deliver burn-in or SRT"
description: "Segment a transcript, save a reusable track style and choose a rendered or switchable subtitle output."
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
---

# Style a subtitle track and deliver burn-in or SRT

For a locked picture, produce one styled review movie and a clean master with a separate text file.

1. Open **Window > Text** and select **Transcript**. If empty, use the panel menu **Generate static transcript** for the finished sequence, choose the spoken language and **Transcribe**.
2. Choose **Captions > Create captions from transcript**. Start with **Subtitle default**, two lines and a 2-frame gap. Try 38 characters per line for English or 16 for Chinese. Click **Create captions**.

![Break captions at a clause](./assets/breaks.svg)

3. Split long captions at a clause boundary in the **Text** panel. Drag segment edges on the caption track to align with speech. Keep names together on a line.
4. Select a caption and open **Properties > Appearance**. For 1080p try white **Fill** and a 3 px dark **Stroke**. Set bottom center in **Align and Transform**, then **Track Style > Create Style > Save to Project**.
5. Press **Cmd+M** (Windows **Ctrl+M**). In **Captions > Export Options** choose **Burn Captions Into Video** for review. For the clean version choose **Create Sidecar File** and set **File Format** to **.srt**. SRT carries timing and text but cannot reproduce the full style.

![Review and delivery frames](./assets/before-after.png)
