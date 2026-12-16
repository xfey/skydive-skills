---
name: fl-studio-newtime
title: "NewTime warp markers and grooves"
description: "Anchor surrounding transients and move only chosen events toward a groove grid."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["NewTime", "Warp Marker", "Groove"]
sources:
  - title: "Image-Line · NewTime"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Newtime.htm"
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
---

# NewTime warp markers and grooves

1. Open `Playlist > Audio Clip menu > Time-warp sample`, or drop audio into NewTime in a Mixer slot. Right-click a Warp Marker to set the downbeat and use Sync to audition against the project.

2. **⇧-click** to insert a Warp Marker. Double-click to add or remove one. Set anchors before and after the transient that needs correction.

3. Drag the middle marker to the target beat. The interval on one side expands as the other contracts. Outer anchors keep the remaining phrase in place.

![Detected → Uneven beats · Warp → Local alignment · Groove → Offset alternate hits](./assets/diagram.svg)

4. Use `Edit > Quantize time` for grid alignment. Load a groove pattern to convert markers within ¼ beat of template positions into yellow Groove Markers. Turn Groove to adjust their displacement.

5. Use `Send to Playlist as audio clip` for the warped audio. Align the downbeat to its destination bar and mute the original clip to hear the corrected timing alone.
