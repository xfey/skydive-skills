---
name: audition-silence-diagnostics
title: "Mark Audio, Delete Silence and multitrack splits"
description: "Tune level and duration thresholds, then mark content, shorten gaps or split clips in place."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Diagnostics", "Delete Silence", "Mark Audio", "Strip Silence"]
sources:
  - title: "Diagnostics effects in Adobe Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/diagnostics-effects-waveform-editor-only.html"
  - title: "Remove silences from your audio recordings | Audition"
    url: "https://helpx.adobe.com/audition/desktop/importing-recording-and-playing/strip-silence.html"
  - title: "Using markers in Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/markers.html"
---

# Mark Audio, Delete Silence and multitrack splits

Detection uses two tests so a short dip inside a phrase can stay inside the same region.

1. In Waveform open `Window > Diagnostics` and choose **Mark Audio** or **Delete Silence**. Expand **Settings** and use **Find Levels** to estimate thresholds.

2. Set **Define Silence As** below the quietest wanted sound for a minimum duration. Set **Define Audio As** above the background for long enough to ignore isolated ticks.

![Find Levels · Silence duration · Mark Audio · Keep time positions · Shorten silence · Close excess gaps](./assets/diagram.svg)

3. **Scan** lists regions. With **Mark Audio**, choose **Mark All** to create ranges for export from **Markers** without changing timing.

4. Under **Delete Silence > Fix By**, **Shortening Silence** keeps the specified milliseconds. **Deleting Silence** silences the interval while preserving file length.

5. In Multitrack open `Effects > Diagnostics > Delete Silence (process)`. **Split Silence** leaves cut portions selected. **Strip Silence** removes them from the track.
