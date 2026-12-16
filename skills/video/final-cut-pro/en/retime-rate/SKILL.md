---
name: final-cut-pro-retime-rate
title: "Custom speed, ripple and pitch preservation"
description: "Calculate a constant retime and control downstream clip movement."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Retime Editor", "Custom Speed", "Preserve Pitch"]
sources:
  - title: "Apple · Change clip speed"
    url: "https://support.apple.com/guide/final-cut-pro/change-clip-speed-ver40b00150/mac"
  - title: "Apple · Preserve pitch in retimed clips"
    url: "https://support.apple.com/guide/final-cut-pro/preserve-pitch-in-retimed-clips-verb6aca45d/mac"
  - title: "Apple · Reset speed changes"
    url: "https://support.apple.com/guide/final-cut-pro/reset-speed-changes-ver15f864aa/mac"
---

# Custom speed, ripple and pitch preservation

Output duration equals source duration divided by the rate expressed as a multiplier.

1. Select a timeline clip and press **⌘R**. Drag the retime handle right for slower playback or left for faster playback.

2. In the Retime menu below the viewer choose `Custom`. Enter **Rate** or **Duration**. At 50% four seconds occupy eight, at 200% they occupy two.

![Four seconds of source · 8 seconds / 4 seconds / 2 seconds](./assets/diagram.svg)

3. Keep `Ripple` checked to move following clips. Clear it to keep later clips in place, limiting expansion to available space.

4. Toggle `Retime > Preserve Pitch` to keep the audio pitch stable. Disable it to let pitch follow the rate change.

5. **⌘R** hides the editor while retaining the rate. **⌥⌘R** resets retiming on the selection.
