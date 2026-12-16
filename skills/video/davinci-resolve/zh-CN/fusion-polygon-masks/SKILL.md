---
name: davinci-resolve-fusion-polygon-masks
title: "Fusion 多边形遮罩与绘制模式运算"
description: "串联遮罩，用相减挖空，用相乘取柔边交集，再限制效果区域。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["多边形", "效果遮罩", "绘制模式", "相减", "相乘"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 1673–1685"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=1673"
---

# Fusion 多边形遮罩与绘制模式运算

**效果遮罩** 在节点处理结果与原输入之间混合。白色应用效果，黑色保留原输入，灰色按比例混合。

1. 按 **Shift+5** 到 Fusion 页，在 MediaIn1 与 MediaOut1 之间插入 `Blur`（模糊）。在空白处按 **Shift+Space** 添加 `Polygon`（多边形），输出接模糊的蓝口。选模糊按 **2**。

2. 选中多边形。单击加角点，落点时拖出贝塞尔手柄，点击首点闭合。用 `Soft Edge` 柔化，用 `Invert` 反选。

3. 将遮罩 **A** 接到遮罩 **B** 的蓝色输入，再把 **B** 接到模糊。下游遮罩出现 `Paint Mode`（绘制模式）。让 B 与 A 部分交叠。

![两个重叠遮罩的合并、相减与相乘](./assets/diagram.svg)

4. 合并（Merge）叠加覆盖范围，相减（Subtract）从 A 挖去 B，相乘（Multiply）保留交集并相乘权重。两条 **0.5** 的柔边相交得到 **0.25**。

5. 选 B 按 **1** 查看组合遮罩。接到合并节点时，形状外仍显示背景。要得到真正透明的区域，需使用透明背景。
