---
name: davinci-resolve-split-slip-slide-trims
title: "Trim Edit Mode for roll, slip, slide and split edits"
description: "Roll an audio seam for J and L cuts, slip source frames or slide a clip by trimming its neighbors."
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

# Trim Edit Mode for roll, slip, slide and split edits

Roll changes one shared boundary. Slip changes source In and Out together. Slide moves two boundaries. All three preserve the overall duration within available handles.

1. On `Edit` (**Shift+4**) turn off `Linked Selection` with **Shift+Cmd+L** (Windows **Shift+Ctrl+L**). Press **T**. Center the roll cursor on the **audio** seam so both sides highlight.
2. Roll A1 left of the video cut for a **J-cut** (incoming audio starts early), right for an **L-cut** (outgoing audio continues). Press **/** to preview.

![The audio seam leads or trails a fixed picture cut](./assets/split.svg)

3. Drag the upper body of an interior clip in Trim Edit mode to **slip**. In the four-up viewer watch the top pair for new source In and Out frames. Both timeline cuts stay put.
4. Drag the same clip’s bottom name bar to **slide** the whole clip later. Its source frames stay fixed while the preceding shot grows and the following one shrinks. Press **A** and re-enable Linked Selection.

![Slip changes the source range and slide moves both boundaries](./assets/trim.svg)
