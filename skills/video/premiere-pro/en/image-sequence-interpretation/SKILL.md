---
name: premiere-pro-image-sequence-interpretation
title: "Image Sequences and Interpret Footage: Timebase and Source Rate"
description: "Import numbered stills as video and control clip duration by assigning a source frame rate."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["image sequence", "Interpret Footage", "frame rate", "timebase"]
sources:
  - title: "Import image sequences in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/organize-media/import-files/import-images-as-image-sequence.html"
  - title: "Change clip frame rate in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/modify-clip-properties/change-the-frame-rate-of-a-clip.html"
  - title: "Modify clip properties in Adobe Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/modify-clip-properties/modifying-clip-properties-with-interpret-footage.html"
---

# Image Sequences and Interpret Footage: Timebase and Source Rate

An image sequence contributes one frame per numbered file. Its duration in seconds is frame count divided by interpreted fps.

1. For new imports open **Premiere > Settings > Media** (Windows **Edit > Preferences > Media**). Set **Indeterminate Media Timebase** for sources without a declared rate.

2. Keep a common filename prefix, equal digit counts and consecutive numbers. Press **Cmd+I** (Windows **Ctrl+I**) and select the first numbered file only.

3. Enable **Image Sequence** and import. The Project panel shows one clip. If it ends early, inspect the numbering at the first missing frame.

![Same 120 frames at two source rates](./assets/controls.svg)

4. For an existing item right-click it in **Project** and choose **Modify > Interpret Footage**. Choose **Assume this frame rate** and enter the source fps. 120 frames last 5 seconds at 24 fps or 4 seconds at 30 fps.

5. Interpretation affects the project item across uses. For a single timeline instance press **Cmd+R** (Windows **Ctrl+R**) for **Speed/Duration** instead.
