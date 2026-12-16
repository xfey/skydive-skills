---
name: reaper-swipe-comping
title: "Swipe comping and synchronized areas"
description: "Assemble a comp lane from source ranges, adjust joins and handle edits that lose sync."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Comping", "Comp areas", "Fixed lanes"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 171"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=171"
  - title: "REAPER Videos · Track Lanes & Comping"
    url: "https://www.reaper.fm/videos.php#QKql5MD-dCA"
---

# Swipe comping and synchronized areas

1. On a `Fixed item lanes` track with multiple passes, right-click a lane button. Under `Comping` choose `Comp into new empty lane` to create the destination.

2. Left-drag across the desired passage in a source lane. The highlighted comp area supplies that interval to the comp lane, leaving the original in place.

3. Swipe another lane across part of the same time range to replace just that part. Drag the common edge between adjacent areas to move the handover.

![Swipe into C1](./assets/diagram.svg)

4. Double-click the destination lane button to toggle comping. Turn it off to edit comp items directly without drawing new areas.

5. Direct edits in the comp lane can break synchronization. Right-click the comp area and use `Comping > Copy edited media items to new lane and re-comp` to keep the edited version in a new source lane before switching choices.

6. For another assembly, right-click the lane button and choose `Comp into new copy of this lane`. Each comp has its own boundaries.
