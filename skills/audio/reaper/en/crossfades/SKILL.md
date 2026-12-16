---
name: reaper-crossfades
title: "Auto-crossfade and the Crossfade Editor"
description: "Shape both sides of an overlap and audition its center and duration."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Auto-crossfade", "Crossfade Editor", "Fades"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 145"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=145"
  - title: "REAPER Videos · The Crossfade Editor"
    url: "https://www.reaper.fm/videos.php#2-cqEofBG70"
---

# Auto-crossfade and the Crossfade Editor

1. Toggle `Options > Auto-crossfade media items when editing` with **⌥X** (**Alt+X**). Overlap two audio items on the same lane to create opposing fades.

2. Drag a top corner inward to set a single fade. Right-click the fade curve for shape choices. The overlap length determines how long both sources can contribute.

3. Double-click near the top of the crossfade or use `Edit > Crossfade Editor`. Click a curve to target that pair of adjacent items.

![Overlap gain](./assets/diagram.svg)

4. Adjust the left item’s fade-out and the right item’s fade-in. Link the two edits for symmetrical length changes around the same center.

5. Linear complementary fades keep two identical in-phase signals at unity. Equal-power curves better maintain average power with unrelated sources and can boost correlated material.

6. Use the editor’s transport to loop the join with context. Move the transition away from a transient or shorten the overlap if two attacks sound together.
