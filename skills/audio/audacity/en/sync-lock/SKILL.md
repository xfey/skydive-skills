---
name: audacity-sync-lock
title: "Sync-Lock groups and label boundaries"
description: "Keep audio and labels aligned through duration changes while leaving other groups independent."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Sync-Lock Tracks", "Label Track", "Tracks"]
sources:
  - title: "Audacity Manual · Tracks Menu"
    url: "https://manual.audacityteam.org/man/tracks_menu.html"
  - title: "Audacity Manual · Sync-Locked Track Groups"
    url: "https://manual.audacityteam.org/man/sync_locked_track_groups.html"
  - title: "Audacity Manual · Sync-Locked Track Groups - Time Stretching"
    url: "https://manual.audacityteam.org/man/sync_locked_track_groups_time_stretching.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Sync-Lock groups and label boundaries

Track order defines the groups. Sync-Lock preserves existing offsets and cannot align an already mistimed take.

1. Arrange related audio tracks consecutively. Put their label track **below** the last audio track. The next audio track starts another group.

2. Adjacent label tracks at the bottom all belong to that group. Only the final group can omit the label separator.

3. Turn on `Tracks > Keep tracks synchronized (Sync-Lock)`. Select in one member and identify the linked tracks by their panel icons.

![Group A · audio Cut 2 s · Group A · labels 8 → 6 s · Group B · audio Still at 8 s](./assets/diagram.svg)

4. Cut a time span and the group closes the same interval, including unselected members. Inserting time shifts later material and labels together.

5. Shift-click another group’s track panel to include it. Disable the option for a duration change confined to a single member.
