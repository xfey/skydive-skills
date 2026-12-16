---
name: audacity-beat-labels
title: "Beat detection and regular interval labels"
description: "Compare transient-based markers with a fixed count or spacing of numbered point and region labels."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Beat Finder", "Regular Interval Labels", "Label Interval"]
sources:
  - title: "Audacity Manual · Beat Finder"
    url: "https://manual.audacityteam.org/man/beat_finder.html"
  - title: "Audacity Manual · Regular Interval Labels"
    url: "https://manual.audacityteam.org/man/regular_interval_labels.html"
  - title: "Audacity Manual · Label Tracks"
    url: "https://manual.audacityteam.org/man/label_tracks.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Beat detection and regular interval labels

Beat detection follows prominent attacks. Regular labels divide a selection by time even if the sound drifts off the grid.

1. Select the audio alone and run `Analyze > Beat Finder`. Start at the default 65% `Threshold Percentage`. Lower it to detect weaker beats or raise it to reduce extra markers.

2. For exact divisions use `Tools > Regular Interval Labels`. Under `Create labels based on`, choose `Number of Labels` to distribute a count over the selection.

3. Choose `Label Interval` for fixed spacing. At 120 BPM, 60 ÷ 120 = 0.5 s per beat. Disable `Adjust label interval to fit length` to preserve this spacing.

![Beat Finder Detected peaks · Label Interval Every 0.5 s · Adjacent regions Length = interval](./assets/diagram.svg)

4. Set `Length of label region (seconds)` to zero for points. Match it to the interval for contiguous regions. A shorter duration leaves gaps.

5. Set `Label text` and `Begin numbering from`. Including a label track merges output into the first selected label track. Exclude it to create a separate series.
