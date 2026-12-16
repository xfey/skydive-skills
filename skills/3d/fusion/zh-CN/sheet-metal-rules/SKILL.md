---
name: fusion-sheet-metal-rules
title: "钣金规则、K 系数与折弯展开长度"
description: "根据板厚与内半径确定中性轴位置及折弯展开长度。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["钣金规则", "K 系数", "折弯半径"]
sources:
  - title: "Autodesk Fusion · 创建钣金规则"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sheet-Metal/files/SM-CREATE-RULE.htm"
  - title: "Autodesk Fusion · 钣金规则参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sheet-Metal/files/SM-RULES-REF.htm"
---

# 钣金规则、K 系数与折弯展开长度

在**设计 → 钣金 → 修改 → 钣金规则库**中，可复制规则建立变体，也可编辑设计中的规则。

- 设置**单位**、**厚度** t 和内侧**折弯半径** R。**最小间隙**控制接缝与斜接拐角处的间距。

- **线性**展开时，**K 系数**等于中性轴到内表面的距离除以 t。若 t = 2 mm、K = 0.4，中性轴距内表面 0.8 mm。

![90° 折弯的中性轴](./assets/controls.svg)

- 折弯展开长度为 θ × (R + Kt)，θ 为用弧度表示的转向角。若 R = 3 mm，沿用上述板厚和 K 值，90° 折弯两切点之间展开长约 5.97 mm。

- 在此弧长上加两侧切点以外的直段长度。折弯端部的切口由折弯释压形状、宽度和深度另行控制。
