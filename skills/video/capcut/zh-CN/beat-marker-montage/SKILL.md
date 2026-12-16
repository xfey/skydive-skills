---
name: capcut-beat-marker-montage
title: "自动踩点与剪辑点吸附"
description: "自动检测节拍，手动补标记，保持原速对齐片段边缘和内部目标帧。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [自动踩点, 音乐卡点, 标记, 混剪, 节奏]
sources:
  - title: "How to Use Auto Beat Feature in CapCut PC | Beat Sync Video Editing | Capcut Tutorials Ep. 26 · Creative Suite Tutorials"
    url: "https://www.youtube.com/watch?v=GJJXYa2ktaI"
  - title: "极致音乐卡点视频教程：剪映自动踩点功能实操，治愈强迫症的踩点剪辑法 · 大东实战"
    url: "https://www.youtube.com/watch?v=1wt8LolU32E"
---

# 自动踩点与剪辑点吸附

每拍帧数为 **时间线帧率 × 60 ÷ BPM**。120 BPM、30 帧时间线每拍 **15 帧**。速度变化的音乐以实际波形为准。

1. 选中音乐，点时间线工具栏的 `踩点 > 自动踩点`。有多档时先选标记较疏的一档。

2. 对照波形起音检查踩点位置。选中音频按 **M** 补标重音，确定需要切镜的节拍后锁定音频轨。

![四个节拍分成三个镜头](./assets/tracks.svg)

3. 开启 **自动吸附**，拖片段边缘贴合选定标记。四拍一组按 **2 + 1 + 1** 分配，上述条件下时长为 **30 / 15 / 15 帧**。

4. 目标帧要提前四帧时，从片头多裁四帧，将片段起点重新吸附到原标记，再把尾端延长到原结束标记。素材尾部需有四帧余量。
