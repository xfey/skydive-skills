---
name: premiere-pro-synchronize-clips
title: "Synchronize Clips: Waveforms, Timecode and Manual Sync Points"
description: "Align separate timeline recordings by shared audio, timecode, clip edges or numbered markers."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Synchronize", "audio waveform", "timecode", "clip marker"]
sources:
  - title: "Synchronize clips in Timeline panel in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/basic-audio-editing/synchronize-clips-in-the-timeline-panel.html"
  - title: "Edit audio clips in Source Monitor in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/basic-audio-editing/edit-audio-clips-in-the-source-monitor.html"
  - title: "Premiere keyboard shortcuts"
    url: "https://helpx.adobe.com/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# Synchronize Clips: Waveforms, Timecode and Manual Sync Points

Synchronize moves selected timeline items to align a common event. The files remain separate and editable.

1. Place the recordings on separate unlocked tracks. **Shift-click** the relevant clips and choose **Clip > Synchronize**.

2. Select **Audio** and choose the channel containing a common waveform. Silent or unrelated channels cannot establish a match.

3. Use **Timecode** for matching recorded timecode. **Clip Start** aligns In points and **Clip End** aligns Out points. Trim these boundaries to a shared event first.

![Two signals aligned to a common event](./assets/controls.svg)

4. For an internal cue use a matching numbered **Clip Marker** on every component. The option is unavailable if a component lacks a numbered marker.

5. Confirm with **OK**. Compare waveform peaks near both ends. Shift one clip to correct a constant offset. Growing drift requires checking recording clocks or rate interpretation. Select aligned items and use **Clip > Link** to move them together.
