---
name: final-cut-pro-scene-removal
title: "场景移除蒙版与空景参考帧"
description: "用同一镜头中的空景帧移除固定背景。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["场景移除蒙版", "参考", "复合"]
sources:
  - title: "Apple · 使用场景移除蒙版"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver8f4ab60c6/mac"
  - title: "Apple · 使用 Alpha 通道"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver52cf382e/mac"
---

# 场景移除蒙版与空景参考帧

构图、光线或背景运动的变化都可能被误认为前景细节。

1. 在固定镜头的开头或结尾保留空景。先修剪，让空景落在可选参考位置，再应用效果。

2. 按 **⌘5** 搜索“场景移除蒙版”，拖到前景片段，打开视频检查器。

![扣除固定背景，参考帧、前景、复合](./assets/diagram.svg)

3. 在“参考”中选“第一帧”或“最后一帧”。也可选首帧后一秒或尾帧前一秒，避开启停录制时的晃动。

4. 把替换背景放在蒙版片段下方。在两者间插入字幕可让保留的前景遮住文字。参考帧含主体会产生空洞。
