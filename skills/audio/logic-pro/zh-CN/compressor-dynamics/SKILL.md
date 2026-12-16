---
name: logic-pro-compressor-dynamics
title: "压缩器阈值、比率与包络"
description: "根据阈值和比率估算增益衰减，再调节起音、释音和并行混合。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["压缩器", "比率", "拐点", "起音", "释音"]
sources:
  - title: "Apple · Logic Pro · 压缩器主参数"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcead9636ef/mac"
  - title: "Apple · Logic Pro · 压缩器输出参数"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcec5af48de/mac"
---

# 压缩器阈值、比率与包络

传输曲线描述稳定后的电平，起音与释音决定增益跟随曲线的速度。

1. 插入 `音频效果 > 动态 > 压缩器`。选择电路模型，调节动态时先关闭自动增益，将混合设为 100%。

2. 硬拐点下，输入高于阈值 12 dB、比率为 4:1 时，稳定输出高出阈值 3 dB。补偿前的增益衰减为 9 dB。

3. 在可调拐点的模型中，软化 `Knee` 使过渡更渐进。较短起音会更早压住瞬变，较长则让更多起音通过。

![阈值以上的传输关系](./assets/diagram.svg)

4. 缩短释音可在峰值间更快恢复。若指示器随低频周期反复回弹，可延长释音。`Auto` 根据信号调整释音。

5. 用 `Make Up` 匹配旁通电平。降低 `Mix`，在同一插槽中把未压缩的瞬变与压缩信号混合。
