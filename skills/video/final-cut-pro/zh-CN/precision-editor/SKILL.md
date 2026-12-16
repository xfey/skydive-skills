---
name: final-cut-pro-precision-editor
title: "精确度编辑器与未用媒体余量"
description: "展开剪切点两边，根据未用源帧精修。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["精确度编辑器", "媒体余量", "卷动"]
sources:
  - title: "Apple · 使用精确度编辑器"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verc1fac344/mac"
  - title: "Apple · 在时间线中调整转场"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/vercf3c662c/mac"
---

# 精确度编辑器与未用媒体余量

上排为出片段，下排为入片段。变暗的区域是当前剪切点之外的媒体余量。

1. 用 **A** 或 **T** 连按故事情节中的剪切点，或选中后按 **⌃E**。浏览任一变暗区域可预览可用帧。

2. 拖动竖直编辑线同时卷动两边。边缘变红表示已到达源媒体极限。

![剪切点两侧的可用帧，出片段、入片段、未用媒体](./assets/diagram.svg)

3. 只拖动上排结尾或下排开头即可单边波纹修剪。另一段的源边界保持不变。

4. 若有转场，拖动转场主体可移其中心，拖动边缘可在余量内改变长度。

5. 用 **,** 和 **.** 挪动选定的编辑点。按 **Esc** 关闭精确度编辑器。
