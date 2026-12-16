---
name: logic-pro-quick-swipe-comping
title: "Take folders and Quick Swipe Comping"
description: "Assemble a comp from overlapping takes, revise its boundaries and choose between flattening and merging."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Take Folder", "Quick Swipe Comping", "Flatten"]
sources:
  - title: "Apple · Logic Pro · Create and save comps"
    url: "https://support.apple.com/guide/logicpro/create-and-save-comps-lgcpb193382e/mac"
  - title: "Apple · Logic Pro · Edit comps"
    url: "https://support.apple.com/guide/logicpro/edit-comps-lgcpb19217b1/mac"
  - title: "Apple · Logic Pro · Flatten and merge take folders"
    url: "https://support.apple.com/guide/logicpro/flatten-and-merge-take-folders-lgcpb1998a98/mac"
---

# Take folders and Quick Swipe Comping

A take folder plays one selected passage per time span. Its top lane shows the resulting comp.

1. Set `Logic Pro > Settings > Recording > Overlapping Track Recordings > Audio Cycle On` to `Create Take Folder`. Record multiple passes with **C** then **R**.

2. Expand the audio folder. Enable `Quick Swipe Comping` at its upper left. Drag the Pointer across part of a take to replace just that interval in the comp.

3. Drag a selection edge to move a transition. Click an unselected section in a different lane to substitute that take over the same span.

![Swipe selection and resulting comp](./assets/diagram.svg)

4. Choose `Duplicate Comp` in the folder menu to preserve a version. Disable Quick Swipe Comping for cutting and moving take regions themselves.

5. `Flatten` replaces the folder with the selected regions and crossfades. `Flatten and Merge` renders the comp into one new audio file. Both remove alternate lanes from this folder.
