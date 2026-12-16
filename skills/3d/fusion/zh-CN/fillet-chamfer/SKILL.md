---
name: fusion-fillet-chamfer
title: "圆角半径变化、全圆角与倒角"
description: "沿选定边控制滚动半径、弦宽或倒角距离。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["圆角", "全圆角", "倒角"]
sources:
  - title: "Autodesk Fusion · 圆角参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-REF-FILLET.htm"
  - title: "Autodesk Fusion · 倒角参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-REF-CHAMFER.htm"
  - title: "Autodesk Fusion · Fusion 键盘快捷键参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# 圆角半径变化、全圆角与倒角

按 **F** 打开**实体 → 修改 → 圆角**。分组选择边，点 **+** 增加半径不同的选择集。

- **恒定**保持半径。**弦长**固定过渡两端的直线距离，半径可随两面夹角变化。

- **可变**允许沿边增加控制点。分别指定**位置**和**半径**。与相邻面过渡时选择**相切 (G1)** 或**曲率 (G2)**。

![边缘截面](./assets/controls.svg)

- **全圆角**以两侧面之间的圆滑过渡替换**中心面**，大小由相邻几何形状决定。

- **修改 → 倒角**生成直斜面。选**等距离**统一退距，**两个距离**分别控制退距，或用**距离和角度**确定斜率。
