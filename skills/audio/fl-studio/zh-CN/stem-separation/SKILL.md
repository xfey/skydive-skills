---
name: fl-studio-stem-separation
title: "从采样提取分轨"
description: "从混合音频分离鼓、贝斯、人声和其他乐器，并独立分配路由。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["从采样提取分轨", "分轨分离", "人声"]
sources:
  - title: "Image-Line · Stem Separation"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist_stemseparation.htm"
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
---

# 从采样提取分轨

1. 在播放列表（**F5**）点击音频剪辑左上菜单 >【从采样提取分轨】。首次运行会提示下载分离模型。

2. 在四分轨模型的【要提取的分轨】中选择鼓、贝斯、人声或乐器。右键点击复选框可单选一路输出。

3. 在【完成后】选择静音源剪辑，避免与结果叠加。选择静音源轨道还会关闭该行其他剪辑。

![混合剪辑 → 单个波形 · 分离 → 四个声部 · 路由 → 独立插入轨](./assets/diagram.svg)

4. 【播放列表轨道编组】把结果放在原轨下方的子轨。【分配至新混音器轨道】给每个声部单独的效果插入轨。

5. 点击【提取】。独奏新轨可听到相似声音间的串音。分离结果由混合波形估算。已有独立插入轨时可用【导出 > 拆分混音器轨道】。
