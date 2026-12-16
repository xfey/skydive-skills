---
name: fusion-joint-origins
title: "联接原点捕捉、重定向与偏移"
description: "用几何参照放置可重复使用的局部联接坐标系并调整轴向。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["联接原点", "重定向", "捕捉"]
sources:
  - title: "Autodesk Fusion · 创建联接原点"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/ASM-CREATE-JOINT-ORIGIN.htm"
  - title: "Autodesk Fusion · 联接原点参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/GUID-DF48D1FE-01AF-473E-B1D9-C634EFC4C053.htm"
  - title: "Autodesk Fusion · 联接参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/GUID-448D0BF0-6CD8-4E2F-AF94-58BAB7F716EC.htm"
---

# 联接原点捕捉、重定向与偏移

用**设计 → 装配 → 联接原点**在零部件上预先定义坐标系，再与其他零部件配对。

- **简单**采用几何图元上的**捕捉**位置，例如圆边中心。悬停在公共边两侧的不同面上，可改变推断方向。

- **在两个面之间**把捕捉位置放在两平面正中。**两条边的交点**采用两条共面且不平行直线的交点。

![联接原点放置模式](./assets/controls.svg)

- 启用**重定向**。选 **Z 轴**规定主方向，选 **X 轴**确定绕主方向的转角。**翻转**可反转朝向。

- 在局部坐标系内输入**偏移 X**、**偏移 Y**、**偏移 Z**，用**角度**设定转角。创建联接时选保存的原点，使定位跟随其参照。
