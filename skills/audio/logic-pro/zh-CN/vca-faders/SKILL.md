---
name: logic-pro-vca-faders
title: "VCA 推子与音频子组"
description: "跨不同输出联动电平，判断组内推子后发送如何跟随。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["VCA 推子", "子组", "推子后"]
sources:
  - title: "Apple · Logic Pro · 使用 VCA 组"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp4d50f425/mac"
  - title: "Apple · Logic Pro · 创建混音子组"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp8e8310ed/mac"
---

# VCA 推子与音频子组

VCA 为成员通道条施加共同增益变化，音频仍走各自的输出。

1. 按 **X** 选择混音器通道条，选 `选项 > 为所选通道条创建新 VCA`，给生成的 VCA 通道条改名。

2. 要添加成员，点按通道条的 VCA 插槽并选已有推子。选择“无 VCA”可解除分配。

3. VCA 下调 3 dB 会让每个成员都降低 3 dB，保留电平差。各成员可以连接不同的物理输出。

![共用控制与独立音频](./assets/diagram.svg)

4. 成员的推子后发送跟随变化，推子前监听发送保持独立。若只移动下游子组的辅助推子，上游发送保持不变。

5. 要压缩合并波形，将成员输出送到共用总线，在辅助通道插入效果。VCA 本身不汇集可插入处理的音频。
