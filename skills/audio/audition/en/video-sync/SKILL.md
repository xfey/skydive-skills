---
name: audition-video-sync
title: "Video reference tracks and frame-accurate spotting"
description: "Align audio to picture using a matching SMPTE ruler, frame snapping and video timecode overlays."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Video", "Time Display", "SMPTE", "Snap To Frames"]
sources:
  - title: "Import & work with video clips in Adobe Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/video-and-surround-sound/importing-video-video-clips.html"
  - title: "Selecting audio & audio ranges in Adobe audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/selecting-audio.html"
  - title: "Record and edit audio files with Adobe Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/importing-recording-and-playing/recording-audio.html"
---

# Video reference tracks and frame-accurate spotting

A session supports one video clip on its top track. The linked soundtrack appears below and can move independently.

1. In Multitrack place the playhead and choose `Multitrack > Insert File`. Select the video file. Open `Window > Video` for picture playback.

2. Select the video and **⌘**-click (Ctrl-click) its audio clips before moving them together. For independent sound edits leave the video unselected.

![Video reference · One clip per session · Frame grid · Match SMPTE rate · Spot audio · Align the onset](./assets/diagram.svg)

3. Set `View > Time Display` to the SMPTE rate matching the video. Enable `Edit > Snapping > Snap To Frames` to lock positions to picture boundaries.

4. In Video preferences enable **Spot Video Frame When Adjusting Audio Clip**. Drag an audio clip and use the displayed frame and blue dotted line to place its attack.

5. Right-click the Video panel to configure the timecode overlay. **Session** follows session start time. **Media** reads the file’s internal timecode.
