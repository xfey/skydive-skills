---
name: fl-studio-track-groups
title: "Group tracks and Lock to content"
description: "Nest Playlist rows, operate group mute states and pin a draw source to a track."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Track group", "Lock to content", "Group solo"]
sources:
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
---

# Group tracks and Lock to content

1. In the Playlist (**F5**) place the intended child directly below the parent. Right-click its header > `Group with above track`. Repeat down the stack to build the group.

2. Use the parent’s collapse control to fold the child rows. Grouping organizes Playlist rows. A shared audio bus requires separate Mixer routing.

3. On a member’s mute switch use **⌥-click** (**Alt+click**) to toggle group mute or **⌥-right-click** (**Alt+right-click**) for group solo.

![Parent → Grouped children · Lock to content → Repeat pinned clip · Unlocked → Follow picker](./assets/diagram.svg)

4. Right-click the header > `Lock to content`. An empty row adopts the first clip added. A populated row uses its most frequent clip.

5. Click with Draw (**P**) to place the locked source even after changing the Picker selection. Clear the lock to draw freely from the Picker again.

6. For one file per group choose `Playlist menu > Tools > Export all playlist track groups`. Each parent renders with its children. Ungroup a row first to export it separately.
