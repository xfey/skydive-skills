---
name: obs-studio-profiles-scene-collections
title: "Profiles and scene collections"
description: "Switch delivery settings independently of layouts and move both to another installation."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Profile", "Scene Collection", "Global Audio Devices"]
sources:
  - title: "Profiles"
    url: "https://obsproject.com/kb/profiles"
  - title: "Scene Collections"
    url: "https://obsproject.com/kb/scene-collections"
---

# Profiles and scene collections

Each session pairs one profile with one collection. Changing the destination can leave all source placements intact.

1. In `Profile` choose `New...` for defaults or `Duplicate...` to branch from the active settings. Set `Settings > Stream`, `Output` and `Video` in the new profile.

2. Use `Scene Collection > Duplicate...` for an independent copy of scenes, sources, filters and transitions. The collection also stores `Settings > Audio > Global Audio Devices`.

3. Keep canvas dimensions equal across profiles to preserve coordinates. For a smaller file frame, change scaled output resolution alone.

![Two profiles can each drive either scene collection](./assets/diagram.svg)

4. Use `Export...` in both menus. On the destination use `Import...` with the profile folder and the collection JSON separately.

5. Move referenced media separately. Use `File > Check for Missing Files` to relink paths after importing the collection.
