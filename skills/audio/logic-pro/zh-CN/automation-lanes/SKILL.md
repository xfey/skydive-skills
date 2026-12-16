---
name: logic-pro-automation-lanes
title: "轨道与片段自动化编辑"
description: "选择自动化存储位置，用边界点限制电平变化并转换自动化的归属。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["轨道自动化", "片段自动化", "选取框"]
sources:
  - title: "Apple · Logic Pro · 轨道自动化 vs. 片段自动化"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp967649d0/mac"
  - title: "Apple · Logic Pro · 添加自动化点"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpb1a3327b/mac"
  - title: "Apple · Logic Pro · 调整一组自动化点"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpb1a31d82/mac"
---

# 轨道与片段自动化编辑

轨道自动化属于时间轴，片段自动化属于片段并随拷贝和循环一起移动。

1. 按 **A**（`混音 > 显示自动化`）。在轨道头切换“轨道”或“片段”，从自动化参数菜单选音量等参数。

2. 点按曲线添加点，上下拖移改数值，左右拖移改时间。选择片段模式后，在目标片段边界内绘制。

3. 要局部偏移，选择片段，选 `混音 > 创建轨道自动化 > 在片段边界创建两个自动化点`。上下移动内部曲线段。

![限定范围的电平变化](./assets/diagram.svg)

4. 要处理更短区间，用选取框工具横跨曲线拖移，点按选区添加边界点，再拖移框内部分。

5. 打开 `混音 > 转换自动化`。转换可见自动化只转移当前曲线，转换全部则在轨道与片段之间转移所有参数。
