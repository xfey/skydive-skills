---
name: logic-pro-channel-eq
title: "通道均衡器的频段、分析器与中侧处理"
description: "调节钟形与切除滤波器，对照均衡前后频谱并单独处理立体声分量。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["通道均衡器", "分析器", "中侧处理", "Q 值"]
sources:
  - title: "Apple · Logic Pro · 通道均衡器参数"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcef1edc1d7/mac"
  - title: "Apple · Logic Pro · 使用通道均衡器分析器"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcef1edccd9/mac"
---

# 通道均衡器的频段、分析器与中侧处理

通道均衡器将八个频段合为一条响应曲线，分析器另行显示信号能量。

1. 按 **X** 点按通道条空白均衡器显示区，或插入 `音频效果 > 均衡器 > 通道均衡器`。点按图形上方图标启用频段。

2. 横向拖移钟形控制点改频率，上下拖移改增益。提高 Q 值使调节更窄，降低则覆盖更多相邻频率。

3. 两端切除滤波器的斜率单位是 dB/八度。24 dB/八度比 12 dB/八度衰减更快。搁架滤波器在远端维持固定增益。

![滤波器曲线与带宽](./assets/diagram.svg)

4. 在分析器切换 Pre 和 Post，分别查看输入与处理后频谱。用输出增益补偿大范围提升或衰减。

5. 立体声实例在 `Processing` 选 `Mid Only` 处理和信号，或 `Side Only` 处理差信号。仅切除侧信号低频会保留中央低音。
