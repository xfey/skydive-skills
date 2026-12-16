---
name: final-cut-pro-blade-through-edits
title: "切割范围、直通编辑与接合片段"
description: "拆分单层或所有相交层，移除源帧连续的剪切点。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["全部切割", "直通编辑", "接合片段"]
sources:
  - title: "Apple · 将片段剪切为两部分"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver4e30479/mac"
  - title: "Apple · 检测和恢复编辑点"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verfe2eedc5f/mac"
  - title: "Apple · 键盘快捷键"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver90ba5929/mac"
  - title: "Apple · Final Cut Pro 发布说明"
    url: "https://support.apple.com/zh-cn/102825"
---

# 切割范围、直通编辑与接合片段

虚线边界表示两边来自同一媒体且帧连续。

1. 选择待切片段，在浏览条或播放头处用“修剪 > 切割”（**⌘B**）。未选择片段时只切主要故事情节。

2. 按 **⇧⌘B** 切割相交的所有层。若要逐段连续切割，按 **B** 依次点按各位置，完成后按 **A**。

![源帧连续性，直通编辑、滑移后、接合](./assets/diagram.svg)

3. 选中虚线编辑点本身并按 **Delete**。若选中的是片段主体，则会从故事情节中删除那段时长。

4. 也可同时选择相邻两段，选取“修剪 > 接合片段”。滑移或波纹修剪使帧不再连续时，无法直接接合。

5. 从 12.3 起，选中已合成的视频，用“修剪 > 检测编辑点”（**⇧E**）恢复硬剪切。接合误检点，用切割补上漏检的转场。
