---
name: logic-pro-track-freeze
title: "轨道冻结位置与可编辑的插入效果"
description: "缓存乐器或完整推子前信号，并判断哪些处理仍可实时调整。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["冻结", "仅来源", "推子前"]
sources:
  - title: "Apple · Logic Pro · 冻结轨道"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpf1cbfd51/mac"
  - title: "Apple · Logic Pro · 编辑轨道参数"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpfe5986f5/mac"
---

# 轨道冻结位置与可编辑的插入效果

冻结使用临时渲染替代实时处理。渲染位置决定哪些控制仍能编辑。

1. 按 **⌥T**（`轨道 > 配置轨道头`）启用“冻结”。点按目标轨道的雪花按钮。

2. 按 **I** 展开轨道检查器。将“冻结模式”设为“仅来源”，按钮变绿。乐器或 Flex 处理会缓存，音频效果仍实时运行。

3. “推子前”令按钮变蓝，也会渲染插入效果。下游的音量与声像仍可调。

![通道条上的冻结位置](./assets/diagram.svg)

4. 按 **空格键** 开始播放并生成冻结文件。沿雪花按钮上下拖移可把多轨设成相同状态。

5. 再次点按雪花可编辑已缓存的音符、Flex 标记或已渲染的插入效果。改完源素材后重新冻结并播放。
