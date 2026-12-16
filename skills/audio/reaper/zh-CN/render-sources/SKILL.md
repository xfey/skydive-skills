---
name: reaper-render-sources
title: "渲染来源、主控处理与时间范围"
description: "选择信号路径，决定按轨道、媒体对象还是剃刀区域分文件。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["渲染到文件", "分轨", "范围", "剃刀区域"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 419"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=419"
  - title: "REAPER Videos · Adjusting the Render Bounds"
    url: "https://www.reaper.fm/videos.php#vgbKG9UCVcU"
  - title: "Cockos · REAPER User Guide 7.86 · p. 416"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=416"
---

# 渲染来源、主控处理与时间范围

1. 按 **⌥⌘R**（**Ctrl+Alt+R**）打开 `File > Render…`。在 `Render to File` 先选 `Source` 再选 `Bounds`，有些来源自带时间范围。

2. `Master mix` 包含主控处理。`Selected tracks (stems)` 分别输出各轨效果、推子和声像处理后的信号。`Master mix and stems` 同时输出两者。

3. 勾选 `Via master` 让各分轨经过父级与主控。`With master FX` 直接在轨道效果后应用主控效果链。分别压缩后再相加，结果可能与整曲混音不同。

![单一时间范围的输出数](./assets/diagram.svg)

4. `Selected media items` 按对象边缘输出。`Razor edit areas` 依据画出的区域。有 `As one file` 时可将多个范围合并为单个文件。

5. 混音可选 `Entire project`、`Time selection`、`All project regions` 或 `Selected regions`。`=START` 与 `=END` 标记可限定整工程的范围。

6. 设置 `Directory`、`File name`、采样率、通道数与格式。切点后还有衰减时可加尾长。核对输出文件列表后点渲染按钮。
