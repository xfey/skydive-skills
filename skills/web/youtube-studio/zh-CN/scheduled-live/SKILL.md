---
name: yt-studio-scheduled-live
title: "预定编码器直播与摄像头直播"
description: "选择采集方式，并将视频信号接入已预定的观看页。"
app: youtube-studio
app_name: "YouTube Studio"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["直播控制室", "直播码", "摄像头", "编码器"]
sources:
  - title: "YouTube 帮助 · 使用编码器创建直播"
    url: "https://support.google.com/youtube/answer/2907883?hl=zh-Hans"
  - title: "YouTube 帮助 · 使用摄像头直播"
    url: "https://support.google.com/youtube/answer/9227509?hl=zh-Hans"
  - title: "YouTube 帮助 · 管理直播设置"
    url: "https://support.google.com/youtube/answer/9854503?hl=zh-Hans"
---

# 预定编码器直播与摄像头直播

**创建 → 开始直播 → 直播控制室 → 管理 → 安排直播时间**

- 提前开通直播。首次激活可能需要 24 小时。用浏览器摄像头时选**摄像头**，允许摄像头和麦克风权限并选择设备。

- 使用外部编码器时选**直播**，或通过**管理**预定。填写标题、观众群、公开范围、日期和时间，把生成的观看页网址分享给观众。

- 在**管理**中重新打开预定活动。把直播设置中的**推流网址**和**直播码**复制到编码器对应字段，直播码须保密。

![摄像头 → 浏览器采集。编码器 → 推流网址与直播码。管理 → 重新打开活动](./assets/diagram.svg)

- 需要复用时选**选择直播码 → 创建新直播码**。仅频道所有者或管理员能点击隐藏直播码旁的**重置**。须同步更新使用旧直播码的编码器。

- 开始推流，查看活动预览和直播状况。关闭自动开始时，准备好后点击**开始直播**。仅设置预定时间不会提供视频信号。

- 摄像头直播在开播前确认预览和麦克风。结束时点击**结束直播**，再停止外部编码器。
