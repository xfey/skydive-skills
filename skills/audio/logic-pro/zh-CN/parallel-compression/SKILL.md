---
name: logic-pro-parallel-compression
title: "共用辅助通道的并行压缩"
description: "将压缩总线返回混入干声，区分发送量与返回增益对压缩的影响。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["并行压缩", "辅助通道", "总线", "压缩器"]
sources:
  - title: "Apple · Logic Pro · 通过发送效果发送音频"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp8ea0091c/mac"
  - title: "Apple · Logic Pro · 创建混音子组"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp8e8310ed/mac"
  - title: "Apple · Logic Pro · 压缩器输出参数"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcec5af48de/mac"
---

# 共用辅助通道的并行压缩

并行处理保留源通道的输出。将输出直接改接总线则会形成串联子组。

1. 在混音器（**X**）保留各源通道的输出。在“发送”插槽选择同一空闲总线。Logic 创建以该总线为输入的辅助通道。

2. 选“推子后”或“声像后”，让电平变化传到压缩器。把辅助通道输出接到与干声相同的混音目的位置。

3. 在辅助通道选 `音频效果 > 动态 > 压缩器`。将 `Mix` 设为 100% 湿声。降低阈值，直到目标起音触发增益衰减。

![干声输出与压缩返回](./assets/diagram.svg)

4. 调高发送会让该声源更强地触发压缩。调高辅助推子只增加压缩返回量，检测电平保持不变。

5. 要对齐两路时序，在 `Logic Pro > 设置 > 音频 > 通用` 将插件延迟补偿设为“全部”，使辅助与输出处理也参与补偿。
