---
name: final-cut-pro-transition-handles
title: "转场重叠区与修剪控制柄"
description: "分别调整转场时长、中心或底层源边界。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["交叉叠化", "媒体余量", "转场"]
sources:
  - title: "Apple · 如何创建转场"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver761c7150/mac"
  - title: "Apple · 添加转场和淡入淡出"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver761c7432/mac"
  - title: "Apple · 在时间线中调整转场"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/vercf3c662c/mac"
---

# 转场重叠区与修剪控制柄

居中转场会用到出片段尾部和入片段头部的额外帧。

1. 选中剪切点并按 **⌘T** 添加默认转场。按 **⌃⌘5** 打开转场浏览器，可将其他转场拖到剪切点。

2. 居中的 20 帧叠化通常需要两侧各有 10 帧余量。余量不足时接受重叠可能缩短项目。

![二十帧重叠区，出片段、入片段、剪切点](./assets/diagram.svg)

3. 选中转场并按 **⌃D** 输入时间长度。拖动主体可卷动转场并保留转场长度。

4. 按 **⌘+** 放大。拖动左上修剪图标改变**入片段开头**，拖动右上图标改变**出片段结尾**。

5. 这两个图标保持转场长度，但会改变项目总时长。连按编辑点可在精确度编辑器查看未用帧。
