---
name: gimp-blend-spaces
title: "默认与过时混合模式及计算空间"
description: "选择颜色混合公式、计算空间与透明区域的合成方法。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["图层", "默认", "过时", "混合空间", "合成模式"]
sources:
  - title: "GIMP 3.0 — Layer Modes"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-concepts-layer-modes.html"
  - title: "GIMP 3.0 — Legacy Layer Modes"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-concepts-layer-modes-legacy.html"
  - title: "GIMP 3.0 — Image Structure Related Dialogs"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-dialogs-structure.html"
---

# 默认与过时混合模式及计算空间

图层模式决定颜色如何作用，不透明度控制结果的强度。

`窗口 > 可停靠对话框 > 图层`，快捷键 **Cmd+L**（Windows/Linux 为 **Ctrl+L**）

1. 选上层。用**模式**旁的分组开关在**默认**和**过时**间切换。2.10 和 3.0 都有这两组。
2. 默认组中，**相乘**使画面变暗，白色中性。**屏幕**提亮，黑色中性。**柔光**围绕中灰改变反差。
3. 要匹配旧 XCF 的计算方式可选过时组。近似同名的模式可能产生不同的中间调或边缘。

![重叠 · 相乘 · 屏幕](./assets/diagram.svg)

4. 右击图层查看**混合空间**和**合成空间**。从自动开始，在半透明区域比较线性与感知 RGB。
5. 在**合成模式**中，联合保留双方范围，剪辑至背景限制在下方覆盖区，交集仅留重叠处。
