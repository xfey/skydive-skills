---
name: keynote-transparent-prores
title: "用 Apple ProRes 4444 导出透明背景影片"
description: "为动画对象保留 Alpha 通道，便于叠加到其他视频画面上。"
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["Apple ProRes 4444", "无填充", "高级选项", "Alpha 通道"]
sources:
  - title: "在 Mac 上的 Keynote 讲演中导出为 PowerPoint 或其他文件格式 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/export-to-powerpoint-or-another-file-format-tana0d19882a/mac"
  - title: "在 Mac 上的 Keynote 讲演中更改幻灯片背景 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tan52c1cf827/mac"
  - title: "在 Mac 上的 Keynote 讲演中缩小演示文稿文件大小 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tand16e52f8w/16.0/mac/1.0"
  - title: "Creating Animated Video Overlays With Keynote · MacMost"
    url: "https://macmost.com/creating-animated-video-overlays-with-keynote.html"
---

# 用 Apple ProRes 4444 导出透明背景影片

为动画对象保留 Alpha 通道，便于叠加到其他视频画面上。

1. 选择源页面，在`格式 > 背景 > 标准`中选**无填充**。移除整页不透明对象，包括幻灯片布局中的固定图形。

2. 选`文件 > 导出为 > 影片`。选**自行播放**并指定范围，或用**幻灯片放映录制**保留已录制时序。

3. 在`分辨率 > 自定义`中匹配目标画面尺寸。展开**高级选项**，将帧速率设为与剪辑时间线一致。

![无填充（透明画布），ProRes 4444（RGB 与 Alpha），合成（下层视频）](./assets/diagram.svg)

4. 将影片格式设为 **Apple ProRes 4444**，如有幻灯片背景透明选项则启用。H.264 无法保留 Alpha 通道。

5. 导出影片后，在合成软件中将它放到视频上层。无填充区域会透出下层画面。单独播放时的黑底无法区分透明区域和黑色像素。
