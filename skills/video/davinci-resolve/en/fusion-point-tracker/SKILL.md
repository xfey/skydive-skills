---
name: davinci-resolve-fusion-point-tracker
title: "Fusion Tracker pattern search and Match Move"
description: "Size pattern and search regions, choose one or two tracking points and apply motion to a foreground or background."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Tracker", "Match Move", "Adaptive Mode", "Stabilize"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 1724–1729, 1744–1746, 2774–2782"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=1724"
---

# Fusion Tracker pattern search and Match Move

A single point supplies position. Two separated patterns on the same rigid surface also provide the angle and distance changes needed for rotation and scale.

1. In Fusion (**Shift+5**), select MediaIn1, press **Shift+Space** → `Tracker`. Connect the plate to the orange background and Tracker to MediaOut1. Press **1** to display the tracker.

2. Center the inner pattern box on distinctive texture. Expand the outer search box just beyond the largest frame-to-frame displacement. A wide search can find similar features by mistake.

3. For a second point click `Add` in Trackers. Track forward, return to the starting frame and track backward. In `Adaptive Mode`, None retains the original pattern and Every Frame resamples it, risking drift.

![Inner pattern, outer search region and two-point motion geometry](./assets/diagram.svg)

4. Set `Operation > Match Move`. With only the background connected, choose `Merge > BG Only` for stabilization. Enable only motion components supported by the tracks.

5. For match moving connect the overlay to green Foreground and choose `FG Over BG`. Insert Transform on that branch to adjust its offset without changing the track.
