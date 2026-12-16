---
name: obs-studio-nested-scenes-groups
title: "Nested scenes and local groups"
description: "Build a reusable camera composition and distinguish its canvas from a group’s content bounds."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Scene", "Group", "Group Selected Items"]
sources:
  - title: "Sources Guide"
    url: "https://obsproject.com/kb/sources-guide"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
---

# Nested scenes and local groups

Grouping moves items together within a layout. A nested scene gives several layouts a common composition to update.

1. In `Sources` select several rows with **⌘** (**Ctrl** on Windows/Linux), right-click and choose `Group Selected Items`. Drag the group to move all children.

2. Expand the group to edit one item. Its outer bounds follow the contents, so moving an edge item can resize the box. `Ungroup` returns the rows to the parent.

3. For reusable framing create a scene with + in `Scenes`. Put the frame above the camera in `Sources`. Leave unused canvas areas transparent.

![Camera and frame feed a child scene used by two parents](./assets/diagram.svg)

4. In each parent use the + in `Sources`, choose `Scene` and select the existing child. The source includes the child’s canvas, including transparent margins.

5. Crop and position the nested item per parent. Change the camera or frame in the child once to update both. Keep the nesting one-way to avoid recursion.
