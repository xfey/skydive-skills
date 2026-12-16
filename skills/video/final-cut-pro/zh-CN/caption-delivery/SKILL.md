---
name: final-cut-pro-caption-delivery
title: "字幕关联文件、开始时间与内嵌输出"
description: "导入或导出定时文本时统一时间码基准。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["SRT", "关联文件", "隐藏式字幕", "内嵌字幕"]
sources:
  - title: "Apple · 导入隐藏式字幕"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver4185ef95a/mac"
  - title: "Apple · 导出隐藏式字幕"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver245c7581b/mac"
  - title: "Apple · 将角色作为文件共享"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verc9c84cdbc/mac"
  - title: "Apple · Final Cut Pro 11.2 · 导入字幕"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver4185ef95a/11.2/mac/15.6"
  - title: "Apple · Final Cut Pro 11.2 · 导出字幕"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver245c7581b/11.2/mac/15.6"
---

# 字幕关联文件、开始时间与内嵌输出

相对时间减去项目开始时间，绝对时间保留节目时间码。

1. 打开项目，选“文件 > 导入 > 隐藏式字幕”（第 11 版为“文件 > 导入 > 字幕”）。在“导入为角色”指定格式和语言，再设置“插入时间”。

2. 只交付文本时，选取“文件 > 导出隐藏式字幕”（第 11 版为“文件 > 导出字幕”），在“角色”下勾选所需语言子角色。

![项目开始五秒后的一条字幕，项目起点、相对时间、绝对时间](./assets/diagram.svg)

3. 项目从 01:00:00 开始时，第五秒的字幕选“与时间线相对”会写成 00:00:05，选“绝对”则写成 01:00:05。

4. 接收端只读纯文本时取消 SRT 的“包括格式”。输出影片用“导出文件 > 角色 > 字幕”，可内嵌某种语言的可见字幕或嵌入受支持的 CEA-608 数据。
