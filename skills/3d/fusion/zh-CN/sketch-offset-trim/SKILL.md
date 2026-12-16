---
name: fusion-sketch-offset-trim
title: "草图偏移、修剪与延伸"
description: "创建关联偏移轮廓，释放偏移距离或在曲线交界处修整端点。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["偏移", "修剪", "延伸"]
sources:
  - title: "Autodesk Fusion · 偏移草图几何图元"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/SKT-OFFSET.htm"
  - title: "Autodesk Fusion · 修剪或延伸草图几何图元"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/SKT-TRIM-EXTEND.htm"
  - title: "Autodesk Fusion · Fusion 键盘快捷键参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# 草图偏移、修剪与延伸

在**草图 → 修改**中，**偏移**创建新几何图元，**修剪**与**延伸**改变已有曲线的范围。

- 按 **O** 选择曲线、曲线链或轮廓。**一侧**生成单边偏移，**两侧**可分别设距离，**对称**使两边距源曲线相等。

- 删除偏移尺寸只释放距离，仍保留关联。右键单击偏移图示符选**添加偏移尺寸**可恢复距离控制。删除图示符则解除关联。

![边界处的曲线编辑](./assets/controls.svg)

- **修剪**（**T**）删除指针所在位置到相邻交点之间的部分。先将指针悬停在交点处需要删除的一侧，再单击。

- **延伸**将最靠近指针的一端延长至另一曲线。若两端点今后需要保持连接，再添加**重合**约束。
