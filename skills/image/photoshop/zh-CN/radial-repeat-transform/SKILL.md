---
name: photoshop-radial-repeat-transform
title: "自由变换的参考点偏移与等角重复复制"
description: "设置旋转中心，计算等分角度，区分重复变换与重复变换并复制。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [自由变换, 重复变换, 放射图案, 参考点]
sources:
  - title: "在 Photoshop 中复制和变换对象 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/crop-resize-transform/transform-manipulate-reshape/duplicate-objects-as-you-transform.html"
  - title: "在 Photoshop 中移动变换参考点 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/crop-resize-transform/transform-manipulate-reshape/move-reference-point-for-transformations.html"
  - title: "在 Adobe Express 中绘制形状 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/draw-shapes-paths/create-shapes/create-shapes.html"
---

# 自由变换的参考点偏移与等角重复复制

含原件共 **N** 个等分位置时，每次旋转 **360° / N**。例如 24 等分的步长是 **15°**。

1. 将原件放在独立图层。按 **Cmd+R**（Windows **Ctrl+R**）显示标尺，拖出两条垂直相交的参考线标记旋转中心。原件到交点的距离决定半径。
2. 选中图层，取消锚点选择，按 **Option+Cmd+T**（Windows **Alt+Ctrl+T**）变换副本。在选项栏勾选 **切换参考点**。
3. 把参考点拖到交点，输入算好的角度，宽高保持 **100%**。按 **Return**（Windows **Enter**）提交。

![旋转中心，偏移中心，首个副本 · 15°，24 根刻度](./assets/diagram.svg)

4. 再按 **Shift+Option+Cmd+T**（Windows **Shift+Alt+Ctrl+T**）共 **N − 2** 次，每次复制并重复旋转。多按一次会与原件重叠。
5. `编辑 > 变换 > 再次`（**Shift+Cmd+T**（Windows **Shift+Ctrl+T**））只重复变换，不复制。副本呈螺旋状时，检查首次变换是否带有缩放。

![首次复制后重复次数，12 根，24 根，36 根](./assets/settings.svg)
