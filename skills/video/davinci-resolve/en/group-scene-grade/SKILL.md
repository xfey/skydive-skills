---
name: davinci-resolve-group-scene-grade
title: "Group Pre-Clip, Clip, Group Post-Clip and Timeline grades"
description: "Separate shared input corrections, local trims and output looks across four node graphs."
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

# Group Pre-Clip, Clip, Group Post-Clip and Timeline grades

Color processes the four graphs in sequence. Each clip can belong to one group at a time. Group edits propagate to every member.

1. On `Color` (**Shift+6**) hold **Cmd** (Windows **Ctrl**) to select thumbnails. Right-click → `Add Into New Group`. Group by common input or by shared treatment.
2. Choose `Group Pre-Clip` above the node editor. Correct a common cast with `Temp` and `Tint`. The result feeds every member’s Clip graph.
3. Switch to `Clip`. Adjust `Offset` independently and keep tracked windows here so each clip has its own motion.

![Camera correction precedes local trims and the shared scene treatment](./assets/stages.svg)

4. In `Group Post-Clip` adjust contrast and saturation after local corrections. Use `Timeline` for processing across all groups and ungrouped clips.
5. To reuse a post-clip treatment, right-click the viewer → `Grab Still`. Open another group’s empty Post-Clip graph and middle-click the still in Gallery. The copy remains independent.

![A gallery still copies the post-clip look between two groups](./assets/copy.svg)
