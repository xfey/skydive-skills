---
name: fl-studio-make-unique
title: "设为唯一与独立采样副本"
description: "选择独立编辑剪辑设置、样式音符或磁盘音频文件。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["设为唯一", "设为唯一采样", "音频剪辑"]
sources:
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
  - title: "Image-Line · Audio Clips - Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist_audioclip.htm"
---

# 设为唯一与独立采样副本

1. 在播放列表（**F5**）点击剪辑左上角图标。普通副本指向同一样式或音频剪辑通道。裁剪单个实例只改变其播放范围。

2. 在样式剪辑选择【设为唯一】生成独立乐谱。双击该剪辑编辑音符，音源仍然共用。

3. 对音频剪辑执行【设为唯一】会新建通道并引用同一文件。此时可分别设置拉伸模式、音高和混音器目标。

![多个实例 → 共用通道 · 设为唯一 → 共用文件 · 另存独立采样 → 独立文件](./assets/diagram.svg)

4. 选择【设为唯一采样】（Make unique as sample）写出独立文件。在采样编辑器修改或覆盖波形之前指定新文件名。

5. 多选时执行【播放列表菜单 > 编辑 > 设为唯一】（**⇧⌘V**，**Ctrl+Shift+V**）。只调整单个剪辑的增益或淡化时直接拖手柄即可。
