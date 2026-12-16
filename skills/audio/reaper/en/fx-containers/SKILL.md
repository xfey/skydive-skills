---
name: reaper-fx-containers
title: "FX Containers, nested chains and wet mix"
description: "Treat a serial or parallel network as one effect and expose selected internal controls."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Container", "Parallel FX", "Wet", "Parameter mapping"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 344"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=344"
  - title: "REAPER Videos · FX Containers & Parallel Routing"
    url: "https://www.reaper.fm/videos.php#cX5Cq_Roa9E"
---

# FX Containers, nested chains and wet mix

1. Choose `FX > Add` on a track, search for `Container` and double-click it. Select the container to display its inner FX list.

2. Add processors inside that list. They run serially from top to bottom. The outer list determines where the entire block sits relative to other track effects.

3. To branch inside it, right-click the second child and select `Run selected FX in parallel with previous FX`. Nest containers for independent multi-effect branches.

![One container at 70% wet](./assets/diagram.svg)

4. Select the outer container’s own wet control. At 0% it passes the input, at 100% it returns the inner result. Child wet settings still apply within that result.

5. Open the container’s in/out button for `Container channels` and pin maps. When using separate pairs, map the internal outputs back to the channels the parent chain reads.

6. Move a child parameter and choose `Param > Map to container parameter`. Open the track envelope list to automate the exposed control at container level.
