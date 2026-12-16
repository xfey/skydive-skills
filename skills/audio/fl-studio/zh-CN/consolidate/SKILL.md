---
name: fl-studio-consolidate
title: "合并选区或冻结轨道"
description: "原位渲染播放列表素材，保持起点对齐并避免重复处理效果。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["合并播放列表选区", "冻结", "渲染"]
sources:
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
  - title: "Image-Line · Exporting Audio & MIDI"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/fformats_save_export.htm"
---

# 合并选区或冻结轨道

1. 在播放列表（**F5**）选中样式和音频剪辑。执行【工具 > 合并播放列表选区 > 从选区开始】（**⌥⌘C**，**Ctrl+Alt+C**）生成一个音频剪辑。

2. 用 **⇧⌥⌘C**（**Ctrl+Alt+Shift+C**）选择从乐曲开始。保留前置静音后把文件放在第一小节即可对齐。

3. 要逐轨冻结，右键点击所选轨道头 >【合并轨道】。从轨道开始按各轨首个剪辑定位，从乐曲开始则共用起点。

![所选剪辑 → 合为一段 · 轨道起点 → 首个剪辑起点 · 乐曲起点 → 保留前置静音](./assets/diagram.svg)

4. 在渲染设置启用插入效果可录入效果链。若结果还经过同一主轨，关闭主轨效果渲染。保留余音可收录释放段。

5. FL Studio 将原剪辑静音，合并结果通常送到主轨。已处理的音频应避免再次经过相同插入效果。修改时静音成品并取消原剪辑静音。
