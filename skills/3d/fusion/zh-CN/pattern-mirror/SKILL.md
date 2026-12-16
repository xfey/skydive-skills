---
name: fusion-pattern-mirror
title: "阵列分布、特征计算与镜像"
description: "选择重复对象，决定各实例是否单独重算终止位置。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["路径阵列", "镜像", "计算类型", "调整"]
sources:
  - title: "Autodesk Fusion · 阵列参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-REF-PATTERN.htm"
  - title: "Autodesk Fusion · 镜像参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-REF-MIRROR-DIALOG.htm"
  - title: "Autodesk Fusion · 创建路径阵列"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/GUID-EF6AC718-E891-42FE-A2B5-C289D320FEDF.htm"
---

# 阵列分布、特征计算与镜像

打开**实体 → 创建 → 阵列**，对象类型可选**面**、**实体**、时间轴中的**特征**或部件中的**零部件**。

- **矩形阵列**沿轴分布。**范围**指首末间距，**间距**指相邻步距。**环形阵列**绕轴按完全、局部或对称的角度分布。

- **路径阵列**用**起点**偏移首个位置。朝向选**相同**保持源朝向，**路径方向**使副本随路径转向。

![斜面上的特征阵列](./assets/controls.svg)

- 对特征，**计算类型 → 已优化**复制面，速度最快。**相同**复用原结果，**调整**为每个实例重算终止位置，适合止于斜面的切口。

- **创建 → 镜像**沿平面或平整面反射选区。特征镜像有相同的计算选项。镜像实体相接时可选**合并**使其连为一体。
