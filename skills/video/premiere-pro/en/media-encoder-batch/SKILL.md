---
name: premiere-pro-media-encoder-batch
title: "Queue review and master exports with reusable presets"
description: "Save a review encode, queue several sequences and add a second master output per source in Media Encoder."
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

# Queue review and master exports with reusable presets

Three episodes need six files. Keep each sequence as one queue source with two output rows.

1. Press **Cmd+M** (Windows **Ctrl+M**) on a sequence. Set **Format > H.264**. For a 1080p25 SDR review try **VBR, 1 pass**, target **10 Mbps**, AAC stereo **48 kHz**.
2. Choose **Save Preset** beside **Preset** and name it Review-1080p25. Back in **Project** select the three sequences and choose **File > Export > Send to Adobe Media Encoder**.

![A reusable SDR review encode](./assets/review.svg)

3. In the Media Encoder **Queue**, select the existing output rows and apply Review-1080p25. Check **Format** and **Preset**, since direct sends may use the default preset.
4. From **Preset Browser** drag a QuickTime Apple ProRes 422 preset onto each **source name** to add a master. Dropping it onto an existing output replaces that output’s settings.
5. Click **Output File** to set paths such as Review/E01.mp4 and Master/E01.mov. Confirm the master matches source dimensions and frame rate, count six enabled rows and click **Start Queue**.

![Each source gets a review and a master](./assets/queue.svg)
