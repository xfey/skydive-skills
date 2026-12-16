---
name: fusion-form-edit
title: "编辑形状拉伸与 T-Spline 显示模式"
description: "操纵控制网格，用修饰键拖动增加面，比较平滑后的形状。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["编辑形状", "T-Spline", "显示模式"]
sources:
  - title: "Autodesk Fusion · 创建造型参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/GUID-5E68A3D4-1871-4F15-A80A-B0ACF3B9864A.htm"
  - title: "Autodesk Fusion · 编辑形状参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sculpt/files/GUID-DA558854-D0EE-4C36-AD87-AAA743320DB5.htm"
  - title: "Autodesk Fusion · 显示模式参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sculpt/files/GUID-654393DA-BCDB-4AAE-A3E1-B2BF8EC1FB5F.htm"
  - title: "Autodesk Fusion · Fusion 键盘快捷键参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# 编辑形状拉伸与 T-Spline 显示模式

通过**实体 → 创建 → 创建造型**进入造型环境。在**造型 → 修改 → 编辑形状**中选择 T-Spline 顶点、边或面。

- 拖箭头平移，拖圆弧旋转，拖缩放控制柄调整大小。**世界空间**使用固定轴，**选择空间**跟随选区方向。

- 选面或边界边，按 **⌥** 拖动（Windows **Alt** 拖动）可拉伸出新几何形状。普通拖动只移动原网格。拉伸时再按 **⌘**（Windows **Ctrl**）可保持锐化。

![同一 T-Spline 的三种显示模式](./assets/controls.svg)

- 在**实用程序 → 显示模式**中，用**方体**观察网格间距，**控制框**叠加显示网格，**平滑**显示极限曲面。有多个实体时先选择目标。

- Autodesk 列出的三种模式快捷键依次为 macOS **Control+1/2/3**（Windows **Alt+1/2/3**）。点**完成造型**返回设计，参数化模式下造型保留为时间轴特征。
