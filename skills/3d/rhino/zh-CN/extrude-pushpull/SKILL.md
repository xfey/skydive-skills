---
name: rhino-extrude-pushpull
title: "曲线直线挤出与区域推拉"
description: "在独立挤出物件和直接增减面上体积之间选择。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["ExtrudeCrv", "PushPull", "挤出", "延伸", "实体"]
sources:
  - title: "McNeel · Rhino 8 · ExtrudeCrv"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/extrudecrv.htm"
  - title: "McNeel · Rhino 8 · PushPull"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/pushpull.htm"
---

# 曲线直线挤出与区域推拉

**实体 → 挤出平面曲线 → 直线** `_ExtrudeCrv` 以曲线建体。Rhino 8 的**实体 → 推拉** `_PushPull` 直接修改已有面。

- 封闭平面轮廓用**实体=是**封住两端。**方向**可斜挤出，**两侧**以轮廓为中间截面，**至边界**由限制物件确定终点。

- 推拉时选取带有面上曲线的面，点击分区切换是否选中。至少三个区域时可用**反转**交换选区。

![曲线直线挤出与区域推拉 · 直线挤出 / 推拉 · 增加 / 推拉 · 减少](./assets/controls.svg)

- 输入数值前把光标移向所需正方向。红色预览表示减料。脚本形式 `_-PushPull` 始终以曲面法线为正向。

- 相邻面都是平面时，**模式 → 延伸**可伸缩周围面。**挤出**生成新侧面，保留原相邻面。
