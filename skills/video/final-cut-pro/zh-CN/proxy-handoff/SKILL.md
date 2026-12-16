---
name: final-cut-pro-proxy-handoff
title: "仅代理资源库交接与回连"
description: "移交轻量项目，把剪辑结果带回原始资源库。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["仅代理", "将项目拷贝到资源库", "离线剪辑"]
sources:
  - title: "Apple · 创建仅代理项目"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/vere88b1ee9f/mac"
  - title: "Apple · 将片段重新链接到媒体文件"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver26f5c8c9/mac"
  - title: "Apple · 管理 Motion 内容"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver37e11fb98/mac"
---

# 仅代理资源库交接与回连

无法生成代理的音频、静止图像及含 Alpha 通道的视频会以原格式随行。

1. 在浏览器选项目，选取“文件 > 将项目拷贝到资源库 > 新建资源库”。给便携资源库命名并选择目标宗卷。

2. 在“包括”中选“媒体”并勾选“代理媒体”。将媒体目的位置设在便携储存设备。若提示转码则点按“转码”，按 **⌘9** 查看进度。

![带出代理，带回剪辑，原始资源库、便携资源库、项目与代理媒体、已编辑项目](./assets/diagram.svg)

3. 在副本中选“显示 > 媒体播放 > 仅代理”。若项目使用自定义 Motion 内容，将其整合到资源库。

4. 将剪完的项目拷回原始资源库并选“不含媒体的项目”。若外出时导入新素材，需带回其原始媒体。恢复“优化/原始”播放。
