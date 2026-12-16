---
name: yt-studio-live-latency
title: "直播延迟、DVR 与自动启停"
description: "启动编码器前权衡互动延迟、缓冲和回看能力。"
app: youtube-studio
app_name: "YouTube Studio"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["直播延迟", "DVR", "自动开始", "自动停止"]
sources:
  - title: "YouTube 帮助 · 管理直播设置"
    url: "https://support.google.com/youtube/answer/9854503?hl=zh-Hans"
  - title: "YouTube 帮助 · 直播延迟"
    url: "https://support.google.com/youtube/answer/7444635?hl=zh-Hans"
  - title: "YouTube 帮助 · 直播 DVR"
    url: "https://support.google.com/youtube/answer/9296823?hl=zh-Hans"
---

# 直播延迟、DVR 与自动启停

**创建 → 开始直播 → 直播 → 直播设置**

- 开始推流前打开目标编码器活动。开播前设置**直播延迟**，摄像头模式可能不提供相同控件。

- 需要播放稳定或 4K 时选**正常延迟**。偶尔回答问题可选**低延迟**，多数观众通常不足十秒。

- 频繁互动可选**超低延迟**，通常不足五秒，缓冲风险更高。低延迟和超低延迟均不支持 4K。

![正常延迟 → 画质与 4K。低延迟 → 通常不足 10 秒。超低延迟 → 通常不足 5 秒](./assets/diagram.svg)

- 打开**启用 DVR**，让观众暂停、回看和继续播放。回到直播点可追上进度。超长直播的回看窗口可能受限。

- 开启**自动开始**后编码器推流即开播。要先看预览请关闭它。**自动停止**会将直播结束与停止推流关联。

- **重用设置**会复制这两个开关。彩排推流前重新核对，避免测试信号意外触发正式直播。
