---
name: davinci-resolve-take-selector
title: "Take Selector slip, Ripple Take and Finalize Take"
description: "Store alternatives at one edit, align their source ranges and choose whether switching takes ripples the timeline."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Take Selector", "Ripple Take", "slip", "alternative takes"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 905–906"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=905"
---

# Take Selector slip, Ripple Take and Finalize Take

A Take Selector holds several sources at one timeline position. Its grade and composite settings apply to whichever take is active.

1. On Edit (**Shift+4**), right-click a timeline clip → `Take Selector`. Drag alternatives from the Media Pool into the open stack. Titles and generators cannot host the selector.

2. Click a take to activate it. Drag horizontally inside a take to slip its source range without moving the timeline cut.

3. Leave `Ripple Take` off to keep the slot duration. Turn it on before selecting a different-length take to move downstream cuts by the difference.

![Slip, ripple and finalize affect source frames, duration and alternatives respectively](./assets/diagram.svg)

4. Press **Esc** to close while keeping alternatives. Double-click the take badge to reopen. The star identifies the current take.

5. To leave just the chosen take close the selector and right-click → `Finalize Take`. This removes the alternatives from that edit, leaving their media in the pool.
