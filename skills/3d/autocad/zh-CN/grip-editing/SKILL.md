---
name: autocad-grip-editing
title: "热夹点、编辑模式与复制"
description: "围绕夹点切换变换，或通过菜单编辑单个多段线线段。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["多功能夹点", "GRIPS", "GRIPMULTIFUNCTIONAL"]
sources:
  - title: "AutoCAD · GRIPS（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-97AD30F3-A1A3-4027-91B7-49008841A447.htm"
  - title: "AutoCAD · GRIPMULTIFUNCTIONAL（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-A88576CB-7CDD-4DC4-819C-EA0F892E72CB.htm"
  - title: "AutoCAD · 只需夹点即可！"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-DidYouKnow/files/GUID-BBEA1F71-EB16-4D49-80D9-970A6909F508.htm"
  - title: "AutoCAD · 关于使用夹点创建多个副本"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-BCD1FCDB-67A2-45B0-9679-063505733210.htm"
  - title: "AutoCAD for Mac · About Editing with Grips"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-01DE459C-21A7-4E92-A1D6-E2C36CD89F0C.htm"
---

# 热夹点、编辑模式与复制

在没有命令运行时选择几何对象。`GRIPS=2` 也显示多段线段中点夹点。单击夹点使其激活。要联动多个夹点，先按 **Shift** 逐个单击，再单击其中一个。

- 直线端点默认**拉伸**，中点可移动整条直线。悬停在多段线段的中点可查看该段专用操作。

- 激活夹点后按**空格**依次切换**拉伸 → 移动 → 旋转 → 缩放 → 镜像**，也可从快捷菜单切换。

![端点 / 拉伸 · 中点 / 移动 · 旋转并复制](./assets/controls.svg)

- 选**基点**可重定支点而保持选择不动。再给一点确定位移或镜像方向。

- 选**复制**保留原对象并连续放置结果。按 **Esc** 结束编辑，再按一次清除夹点。

- `GRIPMULTIFUNCTIONAL` 可启用 **Ctrl** 循环 (1)、悬停菜单 (2) 或两者 (3)。多段线直线段上可选**添加顶点**或**转换为圆弧**。
