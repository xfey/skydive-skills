---
name: davinci-resolve-project-timeline-backups
title: "Live Save, Project Backups and timeline recovery"
description: "Set snapshot retention and restore an earlier project, an individual timeline or a deleted timeline."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Live Save", "Project Backups", "Timeline Backups", "Project Manager"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 89–93"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=89"
---

# Live Save, Project Backups and timeline recovery

Live Save updates the current state continuously. Project and timeline backups preserve earlier states independently of Live Save.

1. Press **Cmd+,** (Windows **Ctrl+,**) or open `DaVinci Resolve > Preferences > User > Project Save and Load`. Enable `Project Backups`, `Timeline Backups` or both. Choose a backup location.

2. Set the minute interval and the hourly and daily retention windows. For example, save every **10 minutes** and keep hourly versions for **8 hours**. Newer backups replace the oldest as each window fills.

3. In Project Manager right-click the project → `Project Backups`. Select a timestamp and click `Load`. The backup opens as an independent project.

![Live state, historical project and single timeline recovery scopes](./assets/diagram.svg)

4. For a single sequence right-click its Media Pool entry → `Restore Timeline Backup` and pick the date and time. For a deleted sequence open the Media Pool options → `Deleted Timeline Backups`.

5. Project snapshots exclude gallery stills and LUTs. Source files remain external. To package media with the project use Export Project Archive.
