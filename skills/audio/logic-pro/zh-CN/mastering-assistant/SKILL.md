---
name: logic-pro-mastering-assistant
title: "母带处理助理的分析与电平匹配"
description: "控制分析范围、缩放自动均衡量，并在响度补偿下比较母带处理结果。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["Mastering Assistant", "母带处理助理", "自动均衡", "响度补偿"]
sources:
  - title: "Apple · Logic Pro · 将 Mastering Assistant 添加到项目"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpcdadb295/mac"
  - title: "Apple · Logic Pro · Mastering Assistant 参数"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpa4b810ba/mac"
---

# 母带处理助理的分析与电平匹配

Mastering Assistant 分析立体声输出。开启循环后，分析范围限定在该区段。

1. 按 **X**，点按立体声输出的 `Mastering Assistant` 插槽。若隐藏，在 `Logic Pro > 设置 > 显示 > 混音器` 中启用该按钮。

2. 全项目分析时关闭循环。改变混音平衡后点按 `Reanalyze`。循环开启时按钮变为 `Reanalyze Section`。

3. 先选 `Character`。以 Clean 为基准，其他风格需要 Apple 芯片。用 `Auto EQ` 缩放分析出的校正量，再用 `Custom EQ` 调整宽频段。

![分析范围](./assets/diagram.svg)

4. 调整 `Loudness` 时观察综合 LUFS 和真峰值。中间位置通常接近 −14 LUFS-I，实际取决于混音。拓宽立体声时观察相关度。

5. 启用 `Loudness Compensation` 后用 `Bypass` 作等响比较。测量或并轨处理后的母带前，关闭补偿与旁通。
