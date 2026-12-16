---
name: reaper-stretch-markers
title: "Stretch markers and local rate changes"
description: "Move an attack between anchors and decide where the compensating stretch falls."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Stretch markers", "Playback rate", "Transient"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 196"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=196"
  - title: "REAPER Videos · Stretch Markers"
    url: "https://www.reaper.fm/videos.php#rMg_3AI6MKo"
---

# Stretch markers and local rate changes

1. Select an audio item, position the edit cursor and press **⇧W** (**Shift+W**) for `Item: Add stretch marker at cursor`.

2. For two anchors make a time selection. Right-click the item and choose `Stretch markers > Add stretch markers at time selection`. Add a third marker at the attack between them.

3. Drag the middle marker horizontally. Moving right lengthens the preceding interval and shortens the following one. Material beyond the outer anchors stays in place.

![Move the middle marker](./assets/diagram.svg)

4. Hold **Shift** to bypass snap. **⌘-drag** (**Ctrl-drag**) a marker to ignore other selected or grouped items when correcting only one source.

5. Drag the rate handle vertically to vary rate through the interval. Use **F2** to select the take’s pitch-shift mode and pitch preservation for larger changes.

6. Run `Item: Snap stretch markers in time selection to grid` from **?** > `Main` to align a range. `Item: Remove all stretch markers` removes local warping.
