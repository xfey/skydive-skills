---
name: ableton-live-consolidate-crop
title: "Consolidate and Crop Clip Sample"
description: "Render a timeline selection per track or shorten the sample referenced by a single clip."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Consolidate", "Crop Clip Sample", "Sample Editor"]
sources:
  - title: "Ableton · Live 12 · Arrangement View"
    url: "https://www.ableton.com/en/live-manual/12/arrangement-view/"
  - title: "Ableton · Live 12 · Clip View"
    url: "https://www.ableton.com/en/live-manual/12/clip-view/#cropping-clips"
---

# Consolidate and Crop Clip Sample

Consolidation takes its boundaries from Arrangement. Cropping works inside the clip’s source sample.

1. Drag a time selection across clips and gaps. Use `Edit > Consolidate` or **⌘J** (**Ctrl+J**) to make one clip per populated track.

2. Audio consolidation renders Warp, transposition and clip properties to new samples. Track effects and their automation remain live.

3. For an unlooped clip, set start and end markers. Right-click the Sample Editor and choose `Crop Clip Sample`.

![What becomes the new sample?](./assets/diagram.svg)

4. With looping on, cropping starts at the earlier of clip start and loop start, and ends at loop end.

5. For exact bounds select time inside the editor and choose `Crop Clip Sample to Time Selection`. Live creates a shorter sample.
