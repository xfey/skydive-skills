---
name: rhino-curve-corners
title: "曲线圆角、双距离斜角与延伸"
description: "选择转角连接形式，并控制原曲线端部的保留方式。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Fillet", "Chamfer", "Extend", "曲线圆角", "曲线斜角", "延伸"]
sources:
  - title: "McNeel · Rhino 8 · Fillet"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/fillet.htm"
  - title: "McNeel · Rhino 8 · Chamfer"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/chamfer.htm"
  - title: "McNeel · Rhino 8 · Extend"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/extend.htm"
---

# 曲线圆角、双距离斜角与延伸

在要保留的部分点选。点选位置决定使用交点哪一侧的转角。

- 用**曲线 → 曲线圆角** `_Fillet`，在选第二条曲线前设**半径**。插入的圆弧与两线相切。半径为 0 时修剪或延伸至尖角。

- **曲线斜角** `_Chamfer` 的**距离**按选取顺序指定两边退距。直角处两退距相等时得到 45° 斜角。

![曲线圆角、双距离斜角与延伸 · 曲线圆角 / 曲线斜角 / 延伸](./assets/controls.svg)

- **修剪**控制是否删除多余端部，**组合**控制保留部分与连接段是否成为一条多重曲线。

- 指定边界时用**延伸曲线** `_Extend`，选完边界按 Enter 再点端部。**直线**沿切向，**圆弧**按弧延伸，**使平滑**用于平滑延续。
