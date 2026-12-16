---
name: fusion-revolve
title: "旋转轴投影与角度范围"
description: "控制旋转半径、轴所在位置与旋转起止面。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["旋转", "投影轴", "范围类型"]
sources:
  - title: "Autodesk Fusion · 旋转实体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-REVOLVE-SOLID.htm"
  - title: "Autodesk Fusion · 旋转参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/GUID-D74BB28A-9570-43AD-97A4-E094021C036B.htm"
---

# 旋转轴投影与角度范围

在**设计 → 实体 → 创建 → 旋转**中选闭合轮廓或平整面，再选直线作为**轴**。

- 在中心线一侧绘制径向截面。轮廓贴到轴时可填满中心，留出距离 r 时旋转整圈得到内径 2r。

- **投影轴**将平面外的参照轴投到轮廓平面。取消勾选可绕原空间直线旋转，扫过的半径也随之改变。

![轮廓到轴的距离](./assets/controls.svg)

- **整圈**旋转 360°，**局部**可输入角度。用**一侧**、**两侧**或**对称**控制相对草图平面的角度分布。

- **目标对象**可让旋转止于指定面、实体或平面。用**剪切**生成回转凹槽，或用**新建实体**单独保留旋转体。
