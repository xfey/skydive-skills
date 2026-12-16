---
name: lightroom-classic-video-trim-frames
title: "Library video trims, poster frames and still extraction"
description: "Library video controls define playback bounds, select a thumbnail and create a separate editable still."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Video", "Trim Video", "Poster Frame", "Capture Frame"]
sources:
  - title: "How to work with video in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/organize-photos-in-lightroom-classic/video-lightroom.html"
  - title: "How to export Lightroom Classic files to disk or CD"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/export-photos/export-files-disk-or-cd.html"
  - title: "Use the Quick Develop panel in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/organize-photos-in-lightroom-classic/using-quick-develop-panel.html"
---

# Library video trims, poster frames and still extraction

**Library > Loupe** (**E**) displays playback controls below a video. Drag the current-time indicator for scrubbing and pause near the required frame.

1. Expand **Trim Video** and drag the start and end markers inward. The retained interval becomes the playback range. Reopen the controls to extend it later.
2. Choose **Frame > Set Poster Frame** at a useful moment. This changes the Grid thumbnail independently of the clip’s in point.

![In point · Poster frame · Out point](./assets/controls.svg)

3. Choose **Frame > Capture Frame** for a still. Open the source folder or **All Photographs**, expand the stack and press **D** on the extracted image to edit it.
4. Open **File > Export** with **Cmd+Shift+E** (Windows **Ctrl+Shift+E**). Enable **Include Video Files** and choose H.264 to render the trim. Original preserves the source clip.
