---
name: figma-video-player
title: "视频填充交互与播放状态"
description: "设置视频自动播放、循环与时间跳转，控制跨画框的进度保留。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [视频原型, 播放进度, 智能动画, 播放控件]
sources:
  - title: "Use videos in prototypes"
    url: "https://help.figma.com/hc/en-us/articles/8878274530455-Use-videos-in-prototypes"
  - title: "Add images and videos to designs"
    url: "https://help.figma.com/hc/en-us/articles/360040028034-Add-images-and-videos-to-designs"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 视频填充交互与播放状态

视频以填充形式保存。上传需要支持的付费方案，播放预览使用桌面演示模式。

- 按 **Cmd+Shift+K**（Windows **Ctrl+Shift+K**）打开 **Place image/video**，选不超过 300 MB 的 H.264 MP4/MOV 或 VP8 WebM。点形状替换填充。也可在快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜 **Place image/video**。

- 在 **Prototype → Video** 设置初始自动播放、**Loop** 与 **Sound**。同屏操作从控件直接连到视频层。

- **Play/pause video** 与 **Mute/unmute video** 都支持切换或指定状态。**Set to specific time** 定位绝对时间，**Jump forward/backward in time** 按相对秒数跳转。

![匹配视频层改变尺寸后可继续沿用原播放进度](./assets/video-player.svg)

- 在视频层用 **When video hits** 设置定时触发，**When video ends** 设置播完触发。单次播放需关闭 **Loop**。

- 跨画框使用 **Navigate to → Smart animate** 时，保持视频源、层名和层级一致。取消 **Reset video state** 可续播，开启则重播。
