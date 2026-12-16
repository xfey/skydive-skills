---
name: powerpoint-edit-points
title: "编辑顶点与贝塞尔控制柄约束"
description: "调节顶点两侧的切线方向和弯曲程度，保持形状整体尺寸可独立调整。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [编辑顶点, 任意多边形, 平滑顶点, 直线点, 角部顶点]
sources:
  - title: "通过组合和合并形状来绘制图片 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/draw-a-picture-by-combining-and-merging-shapes"
  - title: "Types of Points (Vertexes) for Shapes in PowerPoint 2016 for Windows | Indezine"
    url: "https://www.indezine.com/products/powerpoint/learn/shapes/2016/types-of-points.html"
---

# 编辑顶点与贝塞尔控制柄约束

右键单击形状选**编辑顶点**，或用`形状格式 > 编辑形状 > 编辑顶点`。拖动黑色方块移动顶点，单击顶点显示白色控制柄。

1. 右键单击线段，选择**曲线段**或**直线段**。曲线从顶点沿控制柄方向延伸，柄越长，对曲线的牵引越强。

2. 右键单击顶点。**平滑顶点**让两柄对称，**直线点**让两柄共线但长度可不同，**角部顶点**允许两侧方向独立变化。

![平滑顶点 (对称)，直线点 (长度独立)，角部顶点 (方向独立)](./assets/edit-points.svg)

3. 在线段上选**添加顶点**可局部调整弯曲。**删除顶点**会重新连接相邻两点。减少顶点可得到更长的连续曲线。

4. **开放路径**从所选顶点断开轮廓，**闭合路径**连接首尾。即使轮廓开放，填充仍可能跨过缺口。
