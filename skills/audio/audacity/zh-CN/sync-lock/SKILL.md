---
name: audacity-sync-lock
title: "同步锁定组与标签轨边界"
description: "改变时长时让音频与标签同步，同时保持其他组独立。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["同步锁定轨道", "标签轨", "轨道"]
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

# 同步锁定组与标签轨边界

轨道顺序决定分组。同步锁定保留已有偏移，录音原有的错位需要另行对齐。

1. 将相关音轨连续排列。把对应标签轨放在最后一条音轨**下方**。再下一条音轨开启新组。

2. 底部连续的多条标签轨都属于该组。只有最后一组可以省略标签轨分隔。

3. 开启 `轨道 > 保持轨道同步（同步与锁定）`。在组内一轨选取音频，通过面板图标识别联动轨道。

![A 组 · 音频 剪去 2 秒，A 组 · 标签 8 → 6 秒，B 组 · 音频 仍在 8 秒](./assets/diagram.svg)

4. 剪掉一段时间时，组内未选轨道也会缩短相同时间。插入时长会同步后移后续素材与标签。

5. 按住 Shift 单击另一组的轨道面板可将其纳入操作。要单独改变一轨时长，先关闭同步锁定。
