---
name: fusion-press-pull-move
title: "推拉、偏移面与移动/复制的作用对象"
description: "根据选择预测 Q 调用的工具，区分面、实体和零部件变换。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["推拉", "偏移面", "移动/复制"]
sources:
  - title: "Autodesk Fusion · 通过“推拉”创建实体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/GUID-02F9ADA3-7556-42A9-8AD1-552728D537AB.htm"
  - title: "Autodesk Fusion · 偏移面"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-OFFSET-FACES.htm"
  - title: "Autodesk Fusion · 移动/复制参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/GUID-FFD25CD3-0707-429E-B0E6-B7F9984CDC4C.htm"
  - title: "Autodesk Fusion · Fusion 键盘快捷键参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# 推拉、偏移面与移动/复制的作用对象

**Q** 调用**实体 → 修改 → 推拉**，可编辑的尺寸由所选几何图元决定。

- 选闭合草图区域调用**拉伸**，选实体边调用**圆角**，选面调用**偏移面**。输入距离前可查看亮显的相切链范围。

- **修改 → 偏移面**沿法线移动表面。圆柱面径向偏移 1 mm，直径变化 2 mm。整体平移圆柱则直径不变。

![推拉随选择切换工具](./assets/controls.svg)

- 按 **M** 打开**移动/复制**。**面**改变实体形状，**实体**在所属零部件内移动几何形状，**零部件**连同局部原点一起移动实例。

- **自由移动**不在参数表记录数值。**平移**可沿零部件或设计坐标轴指定距离，**旋转**指定轴与角度，**点到点**对齐位置。启用**创建副本**保留源对象。
