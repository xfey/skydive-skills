---
name: final-cut-pro-caption-languages
title: "字幕角色、语言副本与格式验证"
description: "对齐不同语言的字幕，并按字幕格式制作独立交付版本。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["隐藏式字幕", "字幕角色", "iTT", "CEA-608"]
sources:
  - title: "Apple · 创建隐藏式字幕"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/vere399dab5e/mac"
  - title: "Apple · 创建多语言隐藏式字幕"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verac5c93e0f/mac"
  - title: "Apple · 将隐藏式字幕转换为其他格式"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver243c646c5/mac"
  - title: "Apple · 调整和排列隐藏式字幕"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verf8d5b6e49/mac"
  - title: "Apple · Final Cut Pro 11.2 · 创建多语言字幕"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verac5c93e0f/11.2/mac/15.6"
  - title: "Apple · 键盘快捷键"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver90ba5929/mac"
---

# 字幕角色、语言副本与格式验证

字幕角色指定格式，子角色承载文字独立的不同语言版本。

1. 选取“修改 > 编辑角色”，添加 SRT、iTT 或 CEA-608 字幕角色。在角色下添加语言并点按“应用”。

2. 按 **⌥C** 在播放头位置添加字幕。编辑器已打开时用 **⌃⌥C**。选择多行字幕，按 **⌃⌥⌘C** 将各行拆成时间上相邻的单行字幕。

![对齐的语言子角色，英文、中文、共用时序](./assets/diagram.svg)

3. 选择一条隐藏式字幕，按一次 **⌘A** 选中该语言全部字幕。选“编辑 > 隐藏式字幕 > 将字幕复制到新语言”（第 11 版位于“编辑 > 字幕”）。替换副本文字并保留时序。

4. 要改交付格式，选“将字幕复制为新格式”。检查字幕索引中的红色项目，按该格式要求修正时间重叠、不支持的字符或行数限制。
