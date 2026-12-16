---
name: premiere-pro-media-encoder-batch
title: "Media Encoder Queue: Presets and Multiple Outputs per Source"
description: "Batch sequences, append output formats and replace settings on existing queue rows."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Media Encoder", "batch export", "H.264", "ProRes", "preset"]
sources:
  - title: "Create and save custom presets in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/export-files/create-and-save-custom-presets.html"
  - title: "Export to Adobe Media Encoder in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/export-files/export-directly-to-adobe-media-encoder.html"
  - title: "Export settings reference in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/export-files/overview-of-export-settings.html"
  - title: "Encode and export video and audio with Media Encoder | Media Encoder"
    url: "https://helpx.adobe.com/media-encoder/desktop/encoding-and-exporting/encode-export-video-audio.html"
---

# Media Encoder Queue: Presets and Multiple Outputs per Source

A queue source can have several outputs. Each output has its own format, preset, filename and enabled state.

1. Select a sequence and press **Cmd+M** (Windows **Ctrl+M**). Set **Format**, video dimensions, frame rate, bitrate and audio settings. A preset can store these together.

2. Choose **Save Preset** beside **Preset**. In **Project** select sequences and choose **File > Export > Send to Adobe Media Encoder**.

![Example H.264 preset parameters](./assets/review.svg)

3. In Media Encoder expand the source in **Queue**. Select existing output rows and apply the saved preset to change them together.

4. Drag a preset from **Preset Browser** onto the **source name** to add an output. Drop onto an existing output row to replace its settings.

5. Click **Output File** on each row for a distinct path. Disable rows to skip them without removing their settings, then click **Start Queue**.

![Two output rows per sequence](./assets/queue.svg)
