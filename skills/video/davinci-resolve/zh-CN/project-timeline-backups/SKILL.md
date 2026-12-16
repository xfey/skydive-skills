---
name: davinci-resolve-project-timeline-backups
title: "实时保存、项目备份与时间线恢复"
description: "设置历史版本保留周期，恢复旧项目、单条时间线或已删除的时间线。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["实时保存", "项目备份", "时间线备份", "项目管理器"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 89–93"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=89"
---

# 实时保存、项目备份与时间线恢复

实时保存持续更新当前状态。项目和时间线备份可独立保留历史版本，无需依赖实时保存。

1. 按 **Cmd+,**（Windows **Ctrl+,**）或打开 `DaVinci Resolve > 偏好设置 > 用户 > 项目保存和加载`。按需要开启 `项目备份` 与 `时间线备份`，指定备份位置。

2. 设定分钟间隔及按小时、按天保留的范围。例如每 **10 分钟** 备份，小时备份保留 **8 小时**，达到各级保留期限后滚动替换最早版本。

3. 在项目管理器右键点击项目 → `项目备份`。选择时间戳，点击 `加载`。备份作为独立项目打开。

![实时状态、项目历史版本与单条时间线恢复范围](./assets/diagram.svg)

4. 要恢复单条序列，在媒体池右键点击时间线 → `恢复时间线备份`，选择日期时间。已删除的序列从媒体池选项菜单的已删除时间线备份中恢复。

5. 项目快照不含画廊静帧和 LUT。源文件仍在外部。要连同媒体一起打包，使用导出项目存档。
