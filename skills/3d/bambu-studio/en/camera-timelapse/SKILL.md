---
name: bambu-studio-camera-timelapse
title: "Live camera and timelapse modes"
description: "Start a live view and account for the extra travel and tower in smooth capture."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Device", "Status", "camera pane", "Others", "Special mode", "Timelapse"]
sources:
  - title: "Bambu Lab Wiki · Timelapse Functionality Introduction"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/Timelapse"
  - title: "Bambu Lab Wiki · Remote Control & Monitoring"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/remote-control"
  - title: "BambuStudio · PrintConfig.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/libslic3r/PrintConfig.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Live camera and timelapse modes

**Device → Status → camera pane**. Use the play control at the lower left for live video on a connected camera-equipped printer. Streaming can pause during file transfer.

- For a recording set **Prepare → Process → Others → Special mode → Timelapse** before slicing. The available choices depend on the printer.

- **Instant** captures a frame at a layer transition without the dedicated parking move. The head may appear at different positions from frame to frame.

![Instant · on path / Smooth · park and return](./assets/controls.svg)

- **Smooth** moves the head away for consistent framing and can require a prime tower to recover extrusion. Inspect the tower and additional time after slicing.

- Enable **Timelapse** in the print dialog when offered. After completion open **Device → Storage** on supported machines or retrieve the recording from the local card.
