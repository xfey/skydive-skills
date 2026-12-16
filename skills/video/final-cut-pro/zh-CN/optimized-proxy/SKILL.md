---
name: final-cut-pro-optimized-proxy
title: "优化媒体、代理媒体与检视器质量"
description: "选择剪辑媒体，区分切换文件与降低检视器分辨率。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["对媒体进行转码", "首选代理", "ProRes"]
sources:
  - title: "Apple · 创建优化和代理文件"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verb8e5f6fd/mac"
  - title: "Apple · 控制播放质量"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver2fd7a8b94/mac"
  - title: "Apple · 导出最终母版文件"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver0192a47b8/mac"
  - title: "Apple · Final Cut Pro 11.2 · 控制播放质量"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver2fd7a8b94/11.2/mac/15.6"
  - title: "Apple · Final Cut Pro 发布说明"
    url: "https://support.apple.com/zh-cn/102825"
---

# 优化媒体、代理媒体与检视器质量

优化文件使用 ProRes 422。代理文件可同时降低解码负载和帧大小。

1. 选择浏览器片段并选“文件 > 对媒体进行转码”。勾选创建优化或代理媒体。源格式已适合剪辑时优化选项可能变灰。

2. ProRes Proxy 便于剪辑。需更小文件时，第 11 版可用 H.264，12.3 起改为 HEVC。3840 × 2160 的 50% 代理为 1920 × 1080。

![播放媒体选择，摄像机文件、优化媒体、ProRes 422、50% 代理、1920 × 1080](./assets/diagram.svg)

3. 在检视器“显示 > 媒体播放”下，“首选代理”缺少代理时会改用优化或原始媒体。“仅代理”会提示缺少代理。按 **⌘9** 查看转码。

4. “质量”下的“较高性能”降低检视器分辨率。精修前切回“优化/原始”，选择较高画质以全分辨率观察。
