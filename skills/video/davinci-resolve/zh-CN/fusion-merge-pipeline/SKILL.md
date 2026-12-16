---
name: davinci-resolve-fusion-merge-pipeline
title: "Fusion 媒体输入、合并模式与媒体输出"
description: "连接背景、前景和遮罩输入，区分 Alpha 合成与 RGB 混合算法。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["Fusion", "媒体输入", "合并", "媒体输出", "应用模式"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 1341–1343, 1652–1655, 2162–2168"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=1341"
---

# Fusion 媒体输入、合并模式与媒体输出

主 **MediaOut** 把合成结果送回 Resolve。将节点送至检视器 1 或 2 只预览该分支，不会改变最终输出。

1. 按 **Shift+5** 到 Fusion 页，打开时间线片段。从媒体池拖另一片段到节点区空白处，生成 `MediaIn2`。按 **Shift+Space** 添加 `Merge`（合并）。

2. MediaIn1 接黄色背景，MediaIn2 接绿色前景，合并结果接 MediaOut1。背景决定画幅尺寸，蓝色效果遮罩限制合成区域。

3. 选 `Apply Mode > Normal`（正常）与 `Operator > Over`（叠加），前景 Alpha 控制覆盖范围。合并节点的中心和大小只定位前景。

![黄色背景、绿色前景、蓝色遮罩接入合并后送到媒体输出](./assets/diagram.svg)

4. 对于 **0–1** 范围内的不透明通道，正片叠底（Multiply）为 **A × B**，白色无影响。滤色（Screen）为 **1 − (1 − A)(1 − B)**，黑色无影响。

5. 混合（Blend）为 **0** 时只显示背景，**1** 时完整应用合成。选前景按 **1**，选 MediaOut1 按 **2**，对照透明边缘。
