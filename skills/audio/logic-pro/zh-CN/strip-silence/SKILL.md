---
name: logic-pro-strip-silence
title: "移除无声段落的阈值与片段边界"
description: "按持续静音拆分音频，通过前后余量保留轻柔起音和衰减尾音。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["移除无声段落", "去除静音", "阈值"]
sources:
  - title: "Apple · Logic Pro · 移除无声段落"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp86ee7672/mac"
  - title: "Apple · Logic Pro · 移除无声片段的用途"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp5e08f225/mac"
---

# 移除无声段落的阈值与片段边界

移除无声段落会生成引用原音频的片段，预览框显示将保留的部分。

1. 选中音频片段按 **⌃X**，或按住 Control 点按它，选 `拆分 > 从音频片段移除无声段落`。

2. 将“阈值”调到背景电平上方。阈值过高时，轻音会被切成多个片段。

3. 增加判定为静音的最短时间可忽略短暂低谷。缩短时间则可分开间隔较近的击打。

![阈值与保留余量](./assets/diagram.svg)

4. 起音前时间将起点提前，释音后时间将终点延后，最远到下一片段起点。两者都不移动片段锚点。

5. 启用“搜索零交叉点”将切口移到附近的过零点，然后点按“好”。间隙仍在时间轴原位。
