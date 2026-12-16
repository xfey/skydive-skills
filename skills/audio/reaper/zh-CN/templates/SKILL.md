---
name: reaper-templates
title: "轨道模板与工程模板的保存范围"
description: "在现有工程插入成组轨道，或用保存的设置初始化新工程。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["轨道模板", "工程模板", "路由"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 63"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=63"
  - title: "REAPER Videos · Track Templates"
    url: "https://www.reaper.fm/videos.php#ipPjRkvYm34"
  - title: "Cockos · REAPER User Guide 7.86 · p. 233"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=233"
---

# 轨道模板与工程模板的保存范围

1. 一起选中相关轨道，包括文件夹父轨与返回轨。选 `Track > Save tracks as track template…`。

2. 模板保留轨道效果、电平、输入和所选轨道之间的路由。与选区外轨道之间的发送和接收不会保存。

3. 保存时选择是否包含对象与包络。把 `.RTrackTemplate` 放在轨道模板目录下，便于从菜单调用。

![模板恢复的内容](./assets/diagram.svg)

4. 用 `Track > Insert track from template` 插入整组轨道。`Offset track template items by edit cursor` 让模板内容相对插入点偏移。

5. 若要保存整套起始布局，先从工作副本移除不需要的媒体，选 `File > Project templates > Save project as template…`。工程设置和现有对象会保留。

6. 在 `File > Project templates` 选模板名新建工程。若希望每次新建都使用它，在 `Preferences > Project` 浏览并指定模板文件。
