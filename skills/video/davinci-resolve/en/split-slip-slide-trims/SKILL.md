---
name: davinci-resolve-split-slip-slide-trims
title: "Shape J and L cuts with rolls, slips and slides"
description: "Offset a dialogue cut and retime a reaction shot without changing the scene duration."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [J-cut, L-cut, roll, slip, slide]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Editor’s Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Editors-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · Trimming"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# Shape J and L cuts with rolls, slips and slides

Start with two adjacent sync clips on V1/A1 and extra source frames beyond both trims. Leave room tone under the cut.

1. On `Edit` turn off `Linked Selection` with **Shift+Cmd+L** (Windows **Shift+Ctrl+L**). Press **T**. Center the roll cursor on the **audio** seam so both sides highlight.
2. Roll A1 left **8 frames** for a J-cut. The next line starts over the listener. Roll right of the picture cut for an L-cut, carrying the outgoing voice under the reaction. Press **/** to preview the edit.

![The audio seam leads or trails a fixed picture cut](./assets/split.svg)

3. For a video-only cutaway between two shots, drag its upper body in Trim Edit mode to **slip**. In the four-up viewer watch the top pair for new source In and Out frames. Both timeline cuts stay put.
4. Drag the same clip’s bottom name bar to **slide** the chosen action later. Its source frames stay fixed while the preceding shot grows and the following one shrinks. Press **A** and re-enable Linked Selection.

![Slip changes the source range and slide moves both boundaries](./assets/trim.svg)
