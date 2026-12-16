---
name: final-cut-pro-three-point-edits
title: "Three-point edits and backtimed overwrites"
description: "Anchor an edit by its first or last frame and route only video or audio."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Overwrite", "source media", "backtiming"]
sources:
  - title: "Apple · Three-point editing guidelines"
    url: "https://support.apple.com/guide/final-cut-pro/three-point-editing-guidelines-verf44671a73/mac"
  - title: "Apple · Add only a clip’s video or audio"
    url: "https://support.apple.com/guide/final-cut-pro/add-only-a-clips-video-or-audio-ver1632d091/mac"
  - title: "Apple · Overwrite clips"
    url: "https://support.apple.com/guide/final-cut-pro/overwrite-clips-ver4e30026/mac"
---

# Three-point edits and backtimed overwrites

Three marks determine a fourth boundary. Two marks supply duration and the third anchors placement.

1. Mark a browser range with **I** and **O**. In the timeline clear an old range with **⌥X** and park at the destination start. Toggle skimming with **S** to avoid a competing target.

2. Use **W** to insert and push later frames, **D** to overwrite for the source duration or **E** to append at the storyline end.

![One target, opposite anchors · D · start / ⇧D · end / Playhead](./assets/diagram.svg)

3. Park at the intended end and use **⇧D** for a backtimed overwrite. **⇧Q** aligns the same end as a connected clip.

4. To preserve a destination interval instead, mark its In and Out and set the source start. **D** draws enough source frames to fill the range.

5. Before editing, **⇧2** routes video only and **⇧3** audio only. Restore **⇧1** for both. The source selection mode persists across edits.
