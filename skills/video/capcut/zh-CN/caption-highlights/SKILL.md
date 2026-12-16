---
name: capcut-caption-highlights
title: "智能字幕批量样式与关键词动画"
description: "校正智能字幕的断句和时间，再用独立文本轨给重读词做回弹动画。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [智能字幕, 识别字幕, 应用到全部, 关键词, 弹字动画]
sources:
  - title: "剪映专业版 · 电脑端功能介绍"
    url: "https://www.capcut.cn/"
  - title: "十六集 如何批量处理字幕 · 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV1uG411i7DP/"
  - title: "CapCut Captions Masterclass · Creative Suite Tutorials"
    url: "https://www.youtube.com/watch?v=t5yFQJy9ZLM"
  - title: "How to Edit Subtitles in CapCut and Fix Their Timing"
    url: "https://www.capcut.com/resource/how-to-edit-subtitles-in-capcut"
---

# 智能字幕批量样式与关键词动画

**应用到全部** 联动字幕样式。独立文本可单独设时长和关键帧，字幕文件导出时不会包含它。

1. 打开 `文本 > 智能字幕 > 识别字幕`，选择口播语言，点 **开始识别**。有独立 **字幕** 栏的版本从该栏进入。先在字幕列表修正人名，再对照波形拖动片段边缘，让每句从第一个字开始显示。
2. 选较长的一句，在 `文本 > 基础` 勾选 **应用到全部**。统一字体、字号、**描边** 和纵向位置，留出独立文本行。需要完整 SRT 时先导出字幕。

![按波形对齐每句起止点，再统一样式](./assets/cues.svg)

3. 取消 **应用到全部**，将关键词从字幕块移到 `文本 > 新建文本` 中。设置对比色，拖动文本两端，从该词起音对齐到原字幕结束。
4. 点独立文本 **缩放** 旁的菱形，第 **0、3、6 帧** 依次设 **85%、112%、100%**。中间值控制放大幅度，后两点的间距控制回落时长。

![上行固定，下行关键词先放大再回落](./assets/pop.svg)
