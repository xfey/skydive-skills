---
name: affinity-designer-fill-rules
title: "交替与旋绕填充规则"
description: "在导出 SVG 前判断重叠子路径的中心为何填实或留孔。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["交替", "旋绕 +2", "旋绕 0", "填充模式", "逆向曲线"]
sources:
  - title: "Affinity Designer 2 · 填充模式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/CurvesShapes/fillMode.html"
  - title: "Affinity Designer 2 · 编辑曲线和形状"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/CurvesShapes/edit_linesAndShapes.html"
  - title: "Affinity Designer 2 · 节点工具"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Tools/tools_node.html"
---

# 交替与旋绕填充规则

在导出 SVG 前判断重叠子路径的中心为何填实或留孔。

1. 选中自相交曲线或多曲线对象，打开**图层 > 填充模式**。规则作用于包含这些路径的同一对象，分层填充的对象各自合成。

2. **交替**计算从目标点向外穿过边界的次数。奇数填充，偶数留空。两个嵌套环无论方向如何，中心均留孔。

![交替与旋绕填充规则 · 交替 · 旋绕 +2 · 旋绕 0](./assets/controls.svg)

3. **旋绕**按穿越方向加减计数。同向双环合计为 ±2，中心填实。反转其中一环后合计为零，中心留孔。

4. 用**节点工具 (A) > 视图 > 显示方向**根据红色区段判断方向。选中内环上的节点，执行**逆向曲线**改变该环的旋绕计数。
