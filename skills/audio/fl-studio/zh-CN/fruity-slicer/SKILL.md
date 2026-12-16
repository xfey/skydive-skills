---
name: fl-studio-fruity-slicer
title: "Fruity Slicer 节拍转写与时序"
description: "把循环切片写入乐谱，分别控制触发时序与切片播放时长。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Fruity Slicer", "自动转储", "切片时序"]
sources:
  - title: "Image-Line · Fruity Slicer - Instrument"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Fruity%20Slicer.htm"
  - title: "Image-Line · Piano roll"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll.htm"
---

# Fruity Slicer 节拍转写与时序

1. 打开【添加 > Fruity Slicer > 加载采样】。载入循环，打开切片菜单选择节拍细分或检测预设。

2. 悬停在切片上从提示栏读取触发音符。点击【将节拍转储到钢琴卷帘】按原起音位置写入序列。

3. 打开转储菜单选择量化或摇摆等方式。手动重排乐谱后关闭 Auto Dump，再编辑速度或长度以保留改动。

![源循环 → 起音标记 · 转写节拍 → 原起音 · 量化 → 均匀时序](./assets/diagram.svg)

4. 在钢琴卷帘（**F7**）改音高即可换切片。插件 PS 可把所有切片上下移调最多 12 个半音。TS 保持音高并改变切片时长。

5. 提高 ATT 柔化开头的咔嗒声，用 DEC 淡出尾部。触发间有空隙时可用 TS 拉长切片，保留钢琴卷帘时序。
