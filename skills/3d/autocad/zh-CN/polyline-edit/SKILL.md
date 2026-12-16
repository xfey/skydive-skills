---
name: autocad-polyline-edit
title: "多段线线段、宽度与合并"
description: "创建连续路径，控制端点间隙、变宽与平滑方式。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["合并", "PLINE", "PL", "PE", "PEDIT"]
sources:
  - title: "AutoCAD · PLINE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-11883C70-6435-4F80-8FB4-F6E933B8FD94.htm"
  - title: "AutoCAD · PEDIT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-0C422AA9-23DD-4650-AD66-68E9D7989E3F.htm"
  - title: "AutoCAD for Mac · PEDIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-C0E37352-51BE-4B67-B984-069BD5341CCD.htm"
  - title: "AutoCAD for Mac · PLINE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-8DDF5E3C-8016-48FB-BFFC-85B0CA9110BC.htm"
---

# 多段线线段、宽度与合并

`PLINE`（`PL`）从**常用 → 绘制 → 多段线**创建单个二维对象（Mac **Draw → Polyline**）。绘制中可切换**圆弧**与**直线**。

- **宽度**设置下一段的起点宽度和端点宽度。端点值成为下一段默认值。连续输入两个 0 恢复零宽路径。

- **闭合**添加封闭段并设置闭合标志。仅捕捉回起点仍可能留下重合的开放端点。

![宽度 / 0 → 12 · 合并 / 添加 · 样条曲线拟合](./assets/controls.svg)

- `PEDIT`（`PE`） → **多条**可选直线和圆弧。确认转换后用**合并**连接共面端点。模糊距离取略大于待合并端点的最大间隙。

- 用**合并类型**选择延伸、添加连接段或两者兼用。PEDIT 的**宽度**统一整条多段线的宽度。

- **拟合**用圆弧穿过顶点。**样条曲线**将顶点用作控制框架。**非曲线化**恢复直线段。
