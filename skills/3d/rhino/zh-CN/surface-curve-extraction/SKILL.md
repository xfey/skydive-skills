---
name: rhino-surface-curve-extraction
title: "交线、边框与结构线提取"
description: "按相交关系、修剪边界、UV 参数或两个视图生成曲线。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Intersect", "IntersectTwoSets", "DupEdge", "DupBorder", "ExtractIsocurve", "Crv2View", "复制边缘", "复制边框"]
sources:
  - title: "McNeel · Rhino 8 · Intersect"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/intersect.htm"
  - title: "McNeel · Rhino 8 · DupEdge"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/dupedge.htm"
  - title: "McNeel · Rhino 8 · DupBorder"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/dupborder.htm"
  - title: "McNeel · Rhino 8 · ExtractIsocurve"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/extractisocurve.htm"
  - title: "McNeel · Rhino 8 · Crv2View"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/crv2view.htm"
---

# 交线、边框与结构线提取

在**曲线 → 从物件建立曲线**中按新曲线应跟随的几何特征选取指令。

- **交集** `_Intersect` 计算公共点或交线。用**两组物件的交集** `_IntersectTwoSets` 排除各组内部的交线。

- **复制边缘** `_DupEdge` 提取指定边缘，包括内部接缝。**复制边框** `_DupBorder` 沿开放边界提取，也包含孔洞。

![交线、边框与结构线提取 · 复制边缘 / 复制边框 / 抽离结构线](./assets/controls.svg)

- **抽离结构线** `_ExtractIsocurve` 取 U 或 V 向曲线。**切换**改变方向，**不论修剪与否**可取得底层曲面上的完整范围。

- 用**曲线 → 从两个视图的曲线** `_Crv2View` 时，在顶视与前视绘制 X 范围对应的平面曲线。结果来自两者挤出面的交集，多次相交会产生分支。
