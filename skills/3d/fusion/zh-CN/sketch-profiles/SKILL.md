---
name: fusion-sketch-profiles
title: "草图轮廓、构造线与剩余自由度"
description: "分别解读轮廓填色与约束线色，定位仍可移动的曲线。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["草图选项板", "构造", "欠约束"]
sources:
  - title: "Autodesk Fusion · Fusion 中的草图"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/SKT-3D-SKETCH.htm"
  - title: "Autodesk Fusion · 在草图中创建构造几何图元"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/SKT-CONSTRUCTION-GEOMETRY.htm"
  - title: "Autodesk Fusion · 查找欠约束的草图几何图元"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/SKT-FIND-UNDERCONSTRAINED.htm"
  - title: "Autodesk Fusion · Fusion 键盘快捷键参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# 草图轮廓、构造线与剩余自由度

在**设计 → 创建草图**中选择平面或平整面。打开**草图选项板 → 显示轮廓**查看闭合的平面区域。

- 蓝色填充表示可选作实体拉伸的区域。端点之间的间隙会阻止闭合，可选两个端点施加**约束 → 重合**。

- 默认浅色画布上，可动曲线显示蓝色，完全约束后变黑。即使闭合矩形的宽高已定，位置未定时仍可滑动。

![闭合轮廓与线条状态](./assets/controls.svg)

- 选中几何图元按 **X** 切换**普通/构造**。虚线表示的构造线可添加约束和尺寸，且不会分隔轮廓。

- **草图选项板 → 查找欠约束**列出剩余图元。选择一行可缩放到对应位置。使一个角点与原点重合可消除两个平移自由度。
