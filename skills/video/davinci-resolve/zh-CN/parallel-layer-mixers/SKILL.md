---
name: davinci-resolve-parallel-layer-mixers
title: "并行混合器与图层混合器的输入优先级"
description: "从同一 RGB 输入分支，按同等权重混合或按图层顺序合成重叠校正。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["并行节点", "图层节点", "键输出", "合成模式"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3333–3339"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3333"
---

# 并行混合器与图层混合器的输入优先级

串行节点将校正后的 RGB 传给下游。分支可对同一输入取样，一路偏移色相不会改变另一路的取样。

1. 按 **Shift+6** 到调色页，选中校正器，按 **Option+P**（Windows **Alt+P**）或右键选 `添加节点 > 添加并行节点`，生成同级节点与并行混合器。

2. 两个绿色输入接同一来源，各自用限定器选区。并行混合器平等混合两路校正，交换输入顺序不改变优先级。

3. 需要优先级时，选中校正器按 **Option+L**（Windows **Alt+L**）添加图层节点。正常合成时，选区重叠处以混合器**最下方输入口**为前景。

![并行输入权重相等，图层混合器下方输入优先](./assets/diagram.svg)

4. 在混合器端交换接线才能改变优先级。仅移动节点方框不会改变端口顺序。满幅前景会盖住上方所有输入。

5. 在前景校正器的 `键 > 键输出 > 增益` 将 **1.00** 向 **0** 降低。右键点击图层混合器 → `合成模式` 可改变混合算法。
