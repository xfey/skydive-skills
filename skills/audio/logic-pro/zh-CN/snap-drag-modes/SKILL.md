---
name: logic-pro-snap-drag-modes
title: "吸附偏移与片段拖移模式"
description: "保留时序偏移、修剪重叠部分，或在消除间隙时联动相邻片段。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["吸附", "拖移", "靠齐", "交叉渐变"]
sources:
  - title: "Apple · Logic Pro · 将项目吸附到网格"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpf7c0f66a/mac"
  - title: "Apple · Logic Pro · 使用拖移模式控制定位"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpf7c0a2ec/mac"
---

# 吸附偏移与片段拖移模式

吸附控制编辑落点，拖移模式决定相邻片段如何变化。

1. 在轨道区域“吸附”菜单中选“智能”，步长随缩放变化。选“小节”或“节拍”则使用固定音乐单位。

2. “将片段吸附到绝对值”使起点落在网格线上。按相对值吸附时，晚 12 个嘀嗒的片段移动后仍晚 12 个嘀嗒。

3. 在“拖移”中选“重叠”保留两边边界。“无重叠”在后一个片段起点处截短前一个片段。

![相同落点下的边界变化](./assets/diagram.svg)

4. “交叉渐入渐出”在音频重叠区添加交叉渐变。拖入相邻片段越深，过渡越长。

5. “左靠齐”向前一片段靠拢，“右靠齐”向后一片段靠拢。在靠齐模式下把片段拖到另一个上会交换位置。
