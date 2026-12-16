---
name: final-cut-pro-metadata-renaming
title: "元数据视图与批量命名记号"
description: "用摄像机元数据和固定分隔符生成可读的浏览器名称。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["应用自定义名称", "元数据", "命名预置"]
sources:
  - title: "Apple · 批量重新命名片段"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver16e105/mac"
  - title: "Apple · 修改元数据视图"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver397297af/mac"
  - title: "Apple · 创建和共享栏集"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verab0506275/mac"
---

# 元数据视图与批量命名记号

命名记号从各片段读取对应值，固定文本在所有名称中重复。

1. 在浏览器选择片段。用信息检查器（**⌘4**）的“元数据视图”菜单显示摄像机、场景和镜头字段。先补齐缺失值。

2. 选取“应用自定义名称 > 编辑”。按住 **⌃** 点按已有命名预置进行复制，或创建新预置。

![格式栏中的元数据记号，摄像机、场景、镜头、浏览器名称](./assets/diagram.svg)

3. 从“片段信息”“日期/时间”或“摄像机”拖动记号到“格式”栏。拖动重排，输入分隔符，按 Delete 删除选定记号。

4. 确认后从“应用自定义名称”选择预置。浏览器片段名称会改变，重新链接时仍使用源文件名。
