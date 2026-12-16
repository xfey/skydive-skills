---
name: logic-pro-beat-breaker
title: "Beat Breaker 切片时序与重复"
description: "映射切片的输入拍位，在固定样式内倒放或重复切片。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11.2–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["Beat Breaker", "输入节拍", "重复", "速度"]
sources:
  - title: "Apple · Logic Pro · Beat Breaker 概览"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpd8d5d067/mac"
  - title: "Apple · Logic Pro · 时间模式"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp1e1f7c86/mac"
  - title: "Apple · Logic Pro · 使用切片"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpae2704b6/mac"
  - title: "Apple · Logic Pro · Logic Pro 12 新功能"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp022a8b80/mac"
---

# Beat Breaker 切片时序与重复

Beat Breaker 处理持续更新的音频缓冲。即使改变来源拍位，切片仍占据固定的输出区间。

1. 在通道条插入 `音频效果 > 多重效果 > Beat Breaker`。点按样式按钮，用 Length 设定重复周期。

2. 点按波形上方的切片编辑条添加标记。左右拖移改变相邻切片长度。连按控制柄移除边界。

3. 在 `Time` 模式上下拖动切片改变输入节拍，左右拖动改变速度。设为 −100% 时该切片按原速倒放。

![固定切片中的输入拍位](./assets/diagram.svg)

4. 按住 **⌘** 上下拖移调整 Curve，改变切片内部速度曲线。在 `Repeat` 模式为每个切片设置最多八次重复。

5. 增大 `De-click` 可平滑切口处的不连续变化。12.3 及以后版本还可用截频、共振和声像模式逐切片滤波和定位。
