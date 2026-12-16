---
name: fusion-sheet-metal-flange
title: "基础凸缘、边凸缘、轮廓凸缘与草图折弯"
description: "选择凸缘输入，决定折弯相对边的位置，或沿草图线折叠。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["凸缘", "折叠", "折弯"]
sources:
  - title: "Autodesk Fusion · 创建基础/边/轮廓凸缘"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sheet-Metal/files/SM-CREATE-BASE-EDGE-CONTOUR-FLANGE.htm"
  - title: "Autodesk Fusion · 基础/边/轮廓凸缘参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sheet-Metal/files/SM-REF-BASE-EDGE-CONTOUR-FLANGE.htm"
  - title: "Autodesk Fusion · 折叠钣金实体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sheet-Metal/files/GUID-D11BA900-A40A-4EC2-85E1-01CBF6BF642C.htm"
  - title: "Autodesk Fusion · 折叠参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sheet-Metal/files/GUID-8411E354-D512-4E08-8049-85426B4A6CF0.htm"
---

# 基础凸缘、边凸缘、轮廓凸缘与草图折弯

**钣金 → 创建 → 凸缘**根据所选草图或钣金边切换生成方式。

- 闭合轮廓创建基础凸缘。选**侧 1**、**侧 2** 或**中心**确定规则厚度相对草图平面的位置。

- 选择现有边创建边凸缘。设定高度、基准面和角度。**折弯位置**决定折弯相对原边的位置。用**两个偏移**限制宽度。

![凸缘输入](./assets/controls.svg)

- 开放链定义轮廓凸缘的截面。沿草图法向指定长度。未替代规则时，板厚与折弯半径取自钣金规则。

- 沿草图折弯用**创建 → 折叠**。先选**固定侧**，再由远及近选共面直线。指定**折弯角度**，将折弯线对齐折弯区的开始、中心或结束位置。
