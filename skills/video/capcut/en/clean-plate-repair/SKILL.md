---
name: capcut-clean-plate-repair
title: "Clean plate repair with a masked freeze frame"
description: "Patch a locked shot with a feathered still, limit its duration and restore foreground crossings."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [object removal, Freeze, clean plate, AI remove, mask]
sources:
  - title: "Expert Guide: Seamlessly Remove Objects from Video in Easy Steps"
    url: "https://www.capcut.com/resource/how-to-remove-objects-from-video"
  - title: "How to Remove Objects with AI Remove in CapCut PC | Easy Object Removal (2026 Step by Step Guide) · Claritics"
    url: "https://www.youtube.com/watch?v=jSWsr75p9M0"
  - title: "【剪映教學】輕鬆消除影片不要的東西、AI去除路人、去Logo · 痞凱踏踏 PKstep"
    url: "https://www.youtube.com/watch?v=Ltx5HaSVHpc"
---

# Clean plate repair with a masked freeze frame

A clean frame from the same locked shot supplies matching background detail. The patch should cover only the affected area and time range.

1. On a spare copy locate a frame with an unobstructed background. Click **Freeze** above the timeline. Place only the generated still above the affected interval and trim both ends.

2. Preserve the source transform. Open `Video > Mask > Rectangle`, cover the unwanted area and its shadow, then feather the boundary over low-detail background.

![A short foreground layer preserves movement over a fixed repair](./assets/tracks.svg)

3. When foreground motion crosses the repair, split the still at the crossing boundaries with **Cmd+B** (Windows **Ctrl+B**). Above that interval place a synchronized original and keyframe a mask to restore the moving foreground.

4. If there is no clean frame, try `Video > Basic > AI remove` where available. Brush the affected region and its shadow, apply removal and compare texture continuity across frames.

![Original region and masked repair](./assets/before-after.png)
