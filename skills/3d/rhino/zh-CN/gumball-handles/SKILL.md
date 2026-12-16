---
name: rhino-gumball-handles
title: "操作轴的变换、挤出与切割控制杆"
description: "区分轴上的控制杆，在拖动中复制物件或单独定位操作轴。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Gumball", "GumballRelocate", "操作轴", "挤出控制杆", "切割控制杆", "可锁点"]
sources:
  - title: "McNeel · Rhino 8 · Gumball"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/gumball.htm"
---

# 操作轴的变换、挤出与切割控制杆

在状态栏打开**操作轴** `_Gumball`。指向控制杆可查看适合当前选集的动作。

- 拖箭头平移，拖平面控制杆在两轴间移动，拖圆弧旋转。单击箭头或弧输入距离或角度。拖动时轻敲 ⌥ Option（Windows 用 Alt）保留副本。

- 拖方块做单轴缩放。按 Shift 拖方块为三轴缩放，拖平面控制杆为双轴缩放。单击方块输入比例，例如 0.5。

![操作轴的变换、挤出与切割控制杆 · 箭头 · 圆弧 · 方块 / 圆点 · 切割线 / 定位操作轴](./assets/controls.svg)

- 拖圆点挤出。按 Shift 拖动时，轮廓向两侧挤出，周围均为平面的选定面则可延伸。封闭平面轮廓的切割控制杆穿过实体时可减料。按 ⌘（Windows 用 Ctrl）改成**凸毂**加料，按 Shift 向**两侧**操作。

- 在菜单圆球选**定位操作轴** `_GumballRelocate`，指定原点与轴向，也可双击控制杆调整操作轴。**可锁点**使用物件锁点，**不锁点**可平滑拖动。
