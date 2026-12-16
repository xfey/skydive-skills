---
name: illustrator-dimension-sheet
title: "尺寸工具：比例、投影、角度与半径"
description: "尺寸工具通过拖动方向切换对齐长度与投影长度、内角与外角、半径与直径。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [尺寸工具, 比例, 直径, 角度尺寸, 工程制图]
sources:
  - title: "尺寸工具选项和设置"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/measure-and-align/plot-and-measure/dimension-tool-options-and-settings.html"
  - title: "绘制对象的线性尺寸"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/measure-and-align/plot-and-measure/plot-linear-dimensions-of-objects.html"
  - title: "绘制对象的角度尺寸"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/measure-and-align/plot-and-measure/plot-angular-dimensions-of-objects.html"
  - title: "绘制对象的径向尺寸"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/measure-and-align/plot-and-measure/plot-radial-dimensions-of-objects.html"
---

# 尺寸工具：比例、投影、角度与半径

缩放决定绘图尺寸与实际尺寸的比例，精度控制测量值显示的小数位数。

1. **设置默认值**　双击工具栏中的**尺寸工具**，设置**单位**、**缩放**和**精度**。比例为 1:10 时，图上 5 mm 代表实际 50 mm。
2. **测量边长**　选**线性尺寸**，悬停到边上出现粉色参考线。拖动使参考线平行于边可标实长，转到水平或垂直方向可标投影。

![量取同一条斜边 · 沿边实长 50.0 mm · 水平投影 43.3 mm](./assets/setup.svg)

3. **计算投影**　长 L 的边与水平线夹角为 θ 时，水平跨度为 **abs(L cos θ)**，垂直跨度为 **abs(L sin θ)**。50 mm、30° 时分别为 43.3 mm 和 25 mm。
4. **选择方向**　用**角度尺寸**从顶点向内拖标内角，向外拖标外角。用**径向尺寸**从圆或正圆弧上向内拖标直径，向外拖标半径。
5. **修改标注**　用**尺寸工具**拖动已有标注可重新定位。按 **V** 选中后在 `窗口 > 属性` 修改设置。扭曲原对象后尺寸可能失效，需重新测量。

![用拖动方向区分标注类型 · 向角内拖，标出内角 · 向内标直径，向外标半径](./assets/result.svg)
