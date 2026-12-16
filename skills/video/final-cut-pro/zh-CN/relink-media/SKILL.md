---
name: final-cut-pro-relink-media
title: "重新链接已移动的原始媒体与替换代理"
description: "分别修复原始与代理文件的链接。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["重新链接文件", "查找全部", "媒体丢失"]
sources:
  - title: "Apple · 将片段重新链接到媒体文件"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver26f5c8c9/mac"
  - title: "Apple · 查找源媒体文件"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verb6acba30/mac"
  - title: "Apple · 创建优化和代理文件"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verb8e5f6fd/mac"
---

# 重新链接已移动的原始媒体与替换代理

代理文件丢失也可能是从未生成过代理。先切到原始媒体播放以判断。

1. 选择受影响的片段、事件或资源库。用“文件 > 重新链接文件 > 原始媒体”或“代理媒体”指定文件类型。

2. 离线素材使用缺失列表，主动替换时选“全部”。整个文件夹移动用“查找全部”，部分素材用“查找所选项目”。

![分别重新链接媒体表示，浏览器片段、原始媒体、摄像机文件、代理媒体、代理文件](./assets/diagram.svg)

3. 定位已知匹配文件。Final Cut Pro 按名称和文件夹结构推断相邻匹配。替换文件需匹配媒体类型、帧速率、通道并覆盖引用范围。

4. 点按“重新链接文件”前用 **Delete** 排除错误匹配。选中已修复的浏览器片段，按 **⇧⌘R** 在访达显示目标。
