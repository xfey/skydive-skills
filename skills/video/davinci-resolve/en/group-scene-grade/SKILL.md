---
name: davinci-resolve-group-scene-grade
title: "Grade a scene in Group Pre-Clip and Post-Clip"
description: "Split a camera correction, per-shot trims and a scene look across three processing stages."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [Group Pre-Clip, Group Post-Clip, scene grading, stills]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Colorist Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · Grouping Clips"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# Grade a scene in Group Pre-Clip and Post-Clip

For two cameras in one room, group by camera **within** the scene. A clip can belong to only one group at a time.

1. On `Color` hold **Cmd** (Windows **Ctrl**) and select the A-camera thumbnails. Right-click → `Add Into New Group` and name it **Room A**. Repeat for **Room B**.
2. Above the node editor select `Group Pre-Clip`. Correct a persistent lens cast with `Temp` and `Tint`. Switch between two A shots to judge the common change. Repeat independently for B.
3. Switch to `Clip`. Adjust exposure on each shot using `Offset` against the same gray wall. Put tracked windows here so every shot keeps its own motion.

![Camera correction precedes local trims and the shared scene treatment](./assets/stages.svg)

4. On A choose `Group Post-Clip`. Set the scene contrast and saturation, then right-click the viewer → `Grab Still`. Label the still **Room POST**.
5. Select B, open its empty `Group Post-Clip` graph and middle-click that still. This copies the look once. Subsequent changes in A stay in A. Keep `Timeline` for corrections that include every scene.

![A gallery still copies the post-clip look between two groups](./assets/copy.svg)
