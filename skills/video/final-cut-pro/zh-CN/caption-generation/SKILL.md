---
name: final-cut-pro-caption-generation
title: "将音频转写为隐藏式字幕与样式化翻译字幕"
description: "根据交付需求生成定时文本或具有样式的连接字幕。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["转写为字幕", "生成字幕", "隐藏式字幕"]
sources:
  - title: "Apple · 创建隐藏式字幕"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/vere399dab5e/mac"
  - title: "Apple · 自动生成翻译字幕"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verd6d52c4e8/mac"
  - title: "Apple · 将隐藏式字幕转换为翻译字幕"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver3a0f2a987/mac"
  - title: "Apple · 隐藏或显示隐藏式字幕"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver4a54140fd/mac"
  - title: "Apple · Final Cut Pro 11.2 · 创建字幕"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/vere399dab5e/11.2/mac/15.6"
  - title: "Apple · Final Cut Pro 发布说明"
    url: "https://support.apple.com/zh-cn/102825"
---

# 将音频转写为隐藏式字幕与样式化翻译字幕

自动转写需要 Apple 芯片。Final Cut Pro 11 最初支持在 macOS Sequoia 或更高版本上转写美式英语。

1. 选择对白片段或范围，按 **⇧⌘C**。第 11 版选“编辑 > 字幕 > 转写为字幕”。当前版本选“编辑 > 生成字幕 > 隐藏式字幕”。

2. 第 11 版生成 iTT 格式的英语字幕。第 13 版中选择音频所用语言，点按“生成”，时间线上方会出现 SRT 隐藏式字幕。部分语言需要 macOS 27 或更高版本。

![两种语音转写结果，语音、隐藏式字幕、SRT 关联文件、翻译字幕、连接的标题字幕](./assets/diagram.svg)

3. 连按隐藏式字幕修改文本。拖动边缘调整时序，在“索引 > 字幕”中检查标红项的格式错误。

4. 从 12.3 起，“生成字幕 > 翻译字幕”（**⇧⌘S**）生成可改样式的连接标题字幕。此功能转写所选语言，名称中的“翻译”不代表自动译成另一种语言。
