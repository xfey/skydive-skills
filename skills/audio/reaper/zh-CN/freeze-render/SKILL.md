---
name: reaper-freeze-render
title: "冻结、渲染分轨与应用对象效果"
description: "按需选择可还原轨道、独立分轨文件或对象内的处理版本。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["冻结", "分轨渲染", "应用效果", "录音版本"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 119"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=119"
  - title: "REAPER Videos · Freezing Parts of an FX Chain"
    url: "https://www.reaper.fm/videos.php#wiwU6F2fhhQ"
---

# 冻结、渲染分轨与应用对象效果

1. 右键点轨道面板，打开 `Render/freeze tracks`。选 `Freeze tracks to stereo` 用推子前渲染结果回放，并保存原效果链供恢复。

2. 后续发送或效果还需 1/2 以外的信号时，选多通道冻结。立体声冻结只保留立体声渲染结果。

3. 要部分冻结，在效果链中选中需固化的最后一个插件。点 `Edit > Freeze track > Freeze track to stereo, up to last selected FX`。后面的插件仍可实时调整。

![处理结果的位置](./assets/diagram.svg)

4. 用 `Render/freeze tracks > Unfreeze tracks` 恢复一层。多次冻结后需要逐层解冻。

5. `Render tracks to stereo stem tracks (and mute originals)` 会新建独立轨道。试听渲染轨时保持原轨静音，避免信号叠加。

6. 右键点所选媒体，用 `Apply track/take FX to items as new take` 局部固化处理。检查仍在运行的轨道插件，以免新版本再次经过同一处理。
