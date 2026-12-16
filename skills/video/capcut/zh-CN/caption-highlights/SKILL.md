---
name: capcut-caption-highlights
title: "批量统一字幕样式，单独弹出关键词"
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

# 批量统一字幕样式，单独弹出关键词

以“保持这个姿势”为例。前半句留在字幕轨，“姿势”在下方另起一行，读到时才弹出。

1. 打开 `文本 > 智能字幕 > 识别字幕`，选择口播语言，点 **开始识别**。有独立 **字幕** 栏的版本从该栏进入。先在字幕列表修正人名，再对照波形拖动片段边缘，让每句从第一个字开始显示。
2. 选最长的一句，在 `文本 > 基础` 勾选 **应用到全部**，设白色中粗字和深色 **描边**，整体上移，底下留出一行空间。

![按波形对齐每句起止点，再统一样式](./assets/cues.svg)

3. 取消 **应用到全部**。从这一句删去“姿势”，点 `文本 > 新建文本`，用黄色在第二行补上。独立文本从“姿”字起音处开始，与原字幕同时结束。
4. 选黄色文本，在第 **0、3、6 帧** 分别给 **缩放** 设 **85%、112%、100%**。若还要导出完整字幕文件，先保留一份未删词的字幕，独立文本不属于字幕轨。

![上行固定，下行关键词先放大再回落](./assets/pop.svg)
