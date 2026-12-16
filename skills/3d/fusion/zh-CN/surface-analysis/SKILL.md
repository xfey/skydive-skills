---
name: fusion-surface-analysis
title: "曲率梳与斑纹反射分析"
description: "读取边的曲率，区分接缝两侧的位置、切向与曲率连续性。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["曲率梳分析", "斑纹分析", "连续性"]
sources:
  - title: "Autodesk Fusion · 分析边的曲率"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/GUID-DAAFFB13-712B-443D-B8E7-EE305BCE7F33.htm"
  - title: "Autodesk Fusion · 分析曲面连续性"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/GUID-3F8BA6D3-5DF2-49FA-BE7D-8CCEF718C795.htm"
---

# 曲率梳与斑纹反射分析

用**设计 → 检验**分析连续性。曲率梳沿曲线采样，斑纹显示跨面的反射变化。

- **曲率梳分析**选取边。梳齿随曲率增大而变长。直线曲率为零，圆弧曲率恒为 1/R。

- 增加**密度**可辨别短过渡段，**缩放**放大梳齿。比较相邻边时使用相同比例查找突变。

![接缝两侧的反射条纹](./assets/controls.svg)

- **斑纹分析**在选定实体上显示条纹。调**方向**和**重复**，让多条条纹穿过接缝。

- 条纹错位提示存在折角。条纹相接但有转折通常为 G1，平顺通过则提示 G2。在**浏览器 → 分析**中编辑保存的分析可换方向比较。
