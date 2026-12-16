---
name: audition-markers-export
title: "Clip and session markers, ranges and batch export"
description: "Set marker scope and export named Waveform ranges as individual files."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Markers", "Cue", "Subclip", "Cart Timer"]
sources:
  - title: "Using markers in Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/markers.html"
  - title: "Clip Markers and Session Markers for Multitrack in Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/clip-markers-for-multitrack-in-audition.html"
  - title: "Removal of CD Authoring | Audition"
    url: "https://helpx.adobe.com/audition/desktop/introduction/removal-of-cd-authoring.html"
  - title: "Learn and understand the default keyboard shortcuts | Audition"
    url: "https://helpx.adobe.com/audition/desktop/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# Clip and session markers, ranges and batch export

A point locates an instant. A range supplies the two boundaries needed to export audio.

1. Open `Window > Markers`. In Multitrack, press **M** with a clip selected for a clip marker or without a selection for a session marker. Remixed and stretched clips do not support clip markers.

2. In Waveform, press **M** with a time selection or right-click a point and choose **Convert To Range**. Set **Start**, **End** or **Duration** in the panel.

![M · Point · One time position · M · Selection · Start and end · Range export · 01.wav    02.wav](./assets/diagram.svg)

3. Choose **Type** by purpose. **Cue** identifies a location, **Subclip** marks a source excerpt and **Cart Timer** stores broadcast timing cues where supported. Audition 26.3 retired CD Track markers and converts old ones to Cue.

4. **⌘**-click (Ctrl-click) nonadjacent ranges. Choose **Export Audio of Selected Range Markers to Separate Files** in the Waveform Markers panel.

5. Enable **Use Marker Names In Filename** or set **Prefix** and **Postfix Starting**. Set **Location**, **Format** and **Sample Type** once for the group.
