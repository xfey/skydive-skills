---
name: final-cut-pro-multicam-assembly
title: "Multicam angle assembly and synchronization"
description: "Group interrupted takes by camera and align angles by timecode, marker or sound."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Multicam Clip", "Camera Angle", "Angle Synchronization"]
sources:
  - title: "Apple · Add camera names and angles"
    url: "https://support.apple.com/guide/final-cut-pro/add-camera-names-and-angles-ver26f5c183/mac"
  - title: "Apple · Create multicam clips"
    url: "https://support.apple.com/guide/final-cut-pro/create-multicam-clips-ver23c764f1/mac"
  - title: "Apple · Sync and adjust camera angles"
    url: "https://support.apple.com/guide/final-cut-pro/sync-and-adjust-camera-angles-ver23c76b1a/mac"
---

# Multicam angle assembly and synchronization

Assembly decides which files share a row. Synchronization positions those rows in time.

1. Select all files from one camera in the browser. In the Info inspector choose a metadata view exposing `Camera Angle` and assign the same value. Repeat per camera.

2. Select the sources and choose `File > New > Multicam Clip`. Click `Use Custom Settings` and set `Angle Assembly` to `Camera Angle`.

![Align rows, retain recording gaps · Camera A / Camera B / Recorder](./assets/diagram.svg)

3. Set `Angle Clip Ordering` to Timecode for sequential recordings with continuous code. Use content creation dates only with consistent camera clocks.

4. For `Angle Synchronization` choose Timecode for jam-synced recordings or `First Marker on the Angle` for matching cues marked with **M**.

5. Enable `Use audio for synchronization` for common reference sound. Set the multicam frame rate deliberately when combining different recording rates.
