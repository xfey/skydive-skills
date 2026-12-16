---
name: fusion-sketch-repetition
title: "草图镜像与阵列间距"
description: "沿构造线镜像曲线，按总范围、间距或角度分布副本。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["镜像", "矩形阵列", "环形阵列"]
sources:
  - title: "Autodesk Fusion · 镜像草图几何图元"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/SKT-CREATE-MIRROR.htm"
  - title: "Autodesk Fusion · 创建矩形草图阵列"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/SKT-CREATE-RECTANGULAR-PATTERN.htm"
  - title: "Autodesk Fusion · 创建环形草图阵列"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/SKT-CREATE-CIRCULAR-PATTERN.htm"
---

# 草图镜像与阵列间距

用**草图 → 创建**在同一草图中重复曲线。如果每个实例的终止位置需要单独计算，可对实体特征做阵列。

- 在**镜像**中选源曲线，激活**镜像线**，选直线或轴。用构造线作镜像线可避免分割轮廓。

- **矩形阵列**沿一个或两个方向复制。**数量**包括源图元。排布四个位置时，**间距** 10 mm 等于**范围** 30 mm。

![源图元与重复图元](./assets/controls.svg)

- 在**环形阵列**中选**中心点**。**完整**按数量等分 360°。局部圆弧用**角度**，首末位置落在总角度的两端。

- **对称**使副本分布在源图元两侧。启用**抑制**并取消个别实例，可跳过指定位置并保持原间距。
