---
name: rhino-surface-fillets
title: "曲面圆角、边缘控制杆与路径类型"
description: "按输入类型选择圆角工具，用半径或路径间距控制过渡。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["FilletSrf", "VariableFilletSrf", "FilletEdge", "滚球", "路径间距", "新增控制杆"]
sources:
  - title: "McNeel · Rhino 8 · ChamferSrf"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/chamfersrf.htm"
  - title: "McNeel · Rhino 8 · VariableFilletSrf"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/variablefilletsrf.htm"
  - title: "McNeel · Rhino 8 · FilletEdge"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/filletedge.htm"
---

# 曲面圆角、边缘控制杆与路径类型

独立的两个面与已经组合的公共边需要不同的选取方式。

- 在**曲面 → 曲面圆角** `_FilletSrf` 设半径，靠近保留侧选两面。**延伸**使圆角继续到面边界，**修剪**切去原面多余部分。

- 两面间尺寸变化时用**不等距曲面圆角** `_VariableFilletSrf`。已有多重曲面边缘用**实体 → 边缘圆角 → 边缘圆角** `_FilletEdge`，可用**连锁边缘**。

![曲面圆角、边缘控制杆与路径类型 · 滚球 / 路径间距 / 新增控制杆](./assets/controls.svg)

- 用**新增控制杆**设局部值，只有新增的控制杆能移除。**连结控制杆**让其他控制杆同步变化。**修剪并组合**前预览急角。

- **滚球**控制生成半径，**路径间距**控制两接触轨迹之间的距离，**与边缘距离**从原始边量起。面间夹角变化时三种方式结果不同。
