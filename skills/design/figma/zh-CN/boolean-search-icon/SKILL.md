---
name: figma-boolean-search-icon
title: "用布尔运算制作像素对齐的搜索图标"
description: "用同心圆减去顶层，轮廓化圆头手柄，再把副本拼合为可导出的矢量路径。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [布尔运算, 减去顶层, 描边轮廓化, 拼合, SVG, 图标设计]
sources:
  - title: "Boolean operations"
    url: "https://help.figma.com/hc/en-us/articles/360039957534-Boolean-operations"
  - title: "Convert strokes to vector paths"
    url: "https://help.figma.com/hc/en-us/articles/33052305733015-Convert-strokes-to-vector-paths"
  - title: "Flatten layers"
    url: "https://help.figma.com/hc/en-us/articles/30101373312279-Flatten-layers"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 用布尔运算制作像素对齐的搜索图标

用两个实心圆做出等厚的 2 px 镜框。保留 **24 × 24** 的外层画框作为导出边界。

1. 在画框 **X 2、Y 2** 放一个 **16 × 16** 的实心圆，在它上方 **X 4、Y 4** 放一个 **12 × 12** 的实心圆。去掉两者描边。选中两圆，在 `Boolean operations` 中选 `Subtract selection`，或按 **Option+Shift+S**（Windows **Alt+Shift+S**）。
2. 上层圆从下层圆中挖空。展开 `Layers` 中的布尔组可继续调整内圆，两圆的圆心都应在 **10, 10**。

![两个同心圆相减，得到中间透明、厚度为两像素的圆环](./assets/subtract.svg)

3. 用钢笔工具 **P** 从 **(15, 15)** 连到 **(21, 21)**。描边 **Stroke 2**，居中，两端选圆头 **Round**。右击手柄选 `Outline stroke` 将描边轮廓化，或按 **Option+Cmd+O**（Windows **Ctrl+Alt+O**）。
4. 选中轮廓化的手柄和圆环，按 **Option+Shift+U**（Windows **Alt+Shift+U**）执行并集 `Union selection`。手柄起点落在环壁内，两条路径有重叠。
5. 按 **Cmd+D**（Windows **Ctrl+D**）复制画框。在副本中只选并集，右击选拼合 `Flatten`，或按 **Option+Shift+F**（Windows **Alt+Shift+F**）。选外层画框以保留留白，设 `Export > + > SVG`。按 **Cmd+K**（Windows **Ctrl+K**）在快捷操作中搜 `Export` 导出。

![手柄轮廓与镜框合并，在导出副本上拼合路径](./assets/union.svg)
