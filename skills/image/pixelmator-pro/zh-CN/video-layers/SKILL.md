---
name: pixelmator-pro-video-layers
title: "视频图层修剪、定时与回放"
description: "拖动预览和修剪片段，错开各层开始时间，在回放中观察蒙版和调色。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["视频图层", "封面帧", "回放"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中处理视频图层"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix7fee5c66d/mac"
  - title: "Mac 版 Pixelmator Pro 中的键盘快捷键和手势"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix71a3304c4/mac"
---

# 视频图层修剪、定时与回放

1. 按 `⇧⌘V` 从访达插入影片。选择视频图层，点按画布下方的“更多”打开“编辑视频”。在时间线中拖移以逐帧预览。

2. 连按某帧，将其设为停止播放时显示的封面帧。向内拖移两端控制柄缩短片段，向外拖回恢复素材。

3. 按住 ⌘ 拖移修剪控制柄，在源素材中平移取用区间并保持时长。在“高级设置”中拖动“开始播放”滑块可延迟该层。

![修剪控制柄 / 平移区间 / 往返播放](./assets/diagram.svg)

4. 在“开始行为”或“结束行为”中选“保留帧”显示静帧，或选“隐藏视频”露出下层。“结束行为”还可选“循环视频”或“来回播放视频”。

5. 要顺序播放，将第二段的延迟设为第一段修剪后的时长。第二段在开始前隐藏，第一段在结束后隐藏。

6. 在视频层添加蒙版、颜色调整或效果。空格键播放整个合成，⌥ 加空格键只播放所选片段。点按播放按钮旁的箭头可选“循环播放”。
