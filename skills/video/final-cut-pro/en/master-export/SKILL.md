---
name: final-cut-pro-master-export
title: "Master files, HDR metadata and export ranges"
description: "Set the output range, master codec and color space for a deliverable."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Export File", "ProRes", "HDR10", "HEVC"]
sources:
  - title: "Apple · Export final mastering files"
    url: "https://support.apple.com/guide/final-cut-pro/export-final-mastering-files-ver0192a47b8/mac"
  - title: "Apple · Export File and Apple Devices destinations"
    url: "https://support.apple.com/guide/final-cut-pro/export-file-and-apple-devices-destinations-ver13664388c/mac"
  - title: "Apple · Export HDR files"
    url: "https://support.apple.com/guide/final-cut-pro/export-hdr-files-ver504d31dd2/mac"
  - title: "Apple · Speed up exports with simultaneous processing"
    url: "https://support.apple.com/guide/final-cut-pro/speed-up-exports-with-simultaneous-processing-verd006aab15/mac"
---

# Master files, HDR metadata and export ranges

Export File reflects the active project and selection. Viewer media playback determines which source representation feeds the export.

1. Use **⌘2** for timeline focus. Mark the desired range with **I** and **O** or clear it with **⌥X** for the whole project. Switch viewer playback to Optimized/Original.

2. Confirm frame rate and color space with **⌘J**. For HDR10 use a Rec. 2020 PQ project. Enter measured content light levels and known mastering display metadata in the project’s Share inspector.

![Output codec choices · Export File / ProRes 422 HQ / 4444 · alpha / HEVC · delivery](./assets/diagram.svg)

3. Choose `File > Share > Export File > Settings`. Use Video and Audio with ProRes 422 HQ for a 10-bit master or ProRes 4444 when alpha must survive.

4. For eligible H.264 or HEVC exports of about three minutes or longer, Allow Export Segmentation distributes segments across available media engines. Confirm the listed duration and color space before Next.
