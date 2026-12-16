---
name: illustrator-dimension-sheet
title: "给产品图标注边长、角度与孔径"
description: "区分斜边实长和水平投影，按比例标出转角与圆孔直径。"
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

# 给产品图标注边长、角度与孔径

以原尺寸吊牌为例，直接在图上量取斜肩、转角和冲孔尺寸。

1. 双击**尺寸工具**，将**单位**设为毫米，**缩放 1:1**，**精度**设为一位小数。缩绘图应改用对应的绘图比例。
2. 选**线性尺寸**，悬停在斜边直到出现粉色参考线。沿平行于边的方向排放尺寸线，标出斜边实长。

![量取同一条斜边，沿边实长 50.0 mm，水平投影 43.3 mm](./assets/setup.svg)

3. 量水平跨度时，从同一斜边拖到尺寸线吸附为水平。长 **50 mm**、倾角 **30°** 的边，水平投影是 **43.3 mm**。
4. 切到**角度尺寸**，指向顶点，向内拖标内角，向外拖标外角。
5. 用**径向尺寸**指向圆孔边缘。向内拖标直径，向外拖标半径。扭曲路径后原尺寸不会自动更新，要重新量取。

![用拖动方向区分标注类型，向角内拖，标出内角，向内标直径，向外标半径](./assets/result.svg)
