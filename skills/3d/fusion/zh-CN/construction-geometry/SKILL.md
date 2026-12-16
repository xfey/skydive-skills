---
name: fusion-construction-geometry
title: "构造平面、轴与交点"
description: "从面、路径和点建立关联参照，供草图、分割和旋转使用。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["构造", "中间平面", "沿路径的平面", "轴"]
sources:
  - title: "Autodesk Fusion · 构造几何图元"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-CONSTRUCT-TOOLS.htm"
  - title: "Autodesk Fusion · 创建中间平面"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-CONSTRUCT-MIDPLANE.htm"
  - title: "Autodesk Fusion · 沿路径创建平面"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-CONSTRUCT-PLANE-ALONG-PATH.htm"
  - title: "Autodesk Fusion · 通过两个点创建轴"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-CONSTRUCT-AXIS-THROUGH-TWO-POINTS.htm"
---

# 构造平面、轴与交点

打开**设计 → 构造**，根据上游编辑后仍需保持的关系选择参照。

- **偏移平面**与一个平整面保持指定距离。**中间平面**平分两平行面之间的距离。**夹角平面**绕直线或直边转动。

- **相切平面**在指定角度位置与圆柱面相切。**通过三点创建平面**用三个不共线的位置确定方向。

![构造平面的定位](./assets/controls.svg)

- **沿路径的平面**垂直于路径切线。**比例**设 0.5 时随路径长度保持在中点，**绝对**则保持距路径起点的距离。

- **通过两点创建轴**可定义旋转轴线。**通过圆柱体/圆锥体/圆环体创建轴**提取中心轴。**通过三个平面创建点**要求三个平面有唯一公共交点。
