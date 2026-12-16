---
name: affinity-designer-constraints
title: "约束、边缘锚定与等比适合"
description: "父对象改变长宽比时，分别控制子对象的位置和缩放。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["锚定", "最小适合", "最大适合", "约束", "锁定子对象"]
sources:
  - title: "Affinity Designer 2 · 约束面板"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Panels/constraintsPanel.html"
  - title: "Affinity Designer 2 · 约束"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/DesignAids/constraints.html"
  - title: "Affinity Designer 2 · 移动工具"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Tools/tools_move.html"
---

# 约束、边缘锚定与等比适合

父对象改变长宽比时，分别控制子对象的位置和缩放。

1. 选中嵌套子对象，打开**窗口 > 约束**，外方框代表父对象。若父级为画板，先选中画板，在上下文工具栏取消**锁定子项**。

2. 单击内方框中的双向箭头可关闭对应轴的缩放。灰色虚线箭头固定该方向的尺寸，白色实线箭头允许缩放。

![约束、边缘锚定与等比适合 · 锚定 · 最小适合 · 最大适合](./assets/controls.svg)

3. 单击两框之间的连线，按当前间距锚定对应边。同时锚定相对两边后，子对象必须随两边伸缩，箭头变为白色虚线。

4. 未锚定时，**最小适合**按比例缩放并让子对象完整可见。**最大适合**等比覆盖父对象，父级长宽比改变时可能裁切超出部分。
