---
name: autocad-tracking-guides
title: "正交、极轴角与对象捕捉追踪"
description: "约束方向或从现有几何对象获取对齐路径并取交点。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["极轴追踪", "POLARMODE", "对象捕捉追踪", "DS", "DSETTINGS", "F8", "F10", "F11"]
sources:
  - title: "AutoCAD · 功能键参考"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-ACAA0279-047D-458E-889F-60BBFDD40489.htm"
  - title: "AutoCAD · POLARMODE（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-D91628CC-9975-4DBF-8D02-10B23A6F3ED5.htm"
  - title: "AutoCAD · 对象捕捉追踪"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-DidYouKnow/files/GUID-6FB309A8-2696-4383-8277-950E9E2756A8.htm"
  - title: "AutoCAD · 关于极轴追踪和 PolarSnap"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-7EC3C63D-EA4E-4E65-A676-C3A3627E3F19.htm"
  - title: "AutoCAD for Mac · DSETTINGS (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-22D029BC-354B-4D7D-B800-B5308C377D6C.htm"
---

# 正交、极轴角与对象捕捉追踪

**F8** 开启正交，沿当前绘图平面的水平或垂直方向移动。**F10** 开启极轴追踪。两者互斥。

- `DSETTINGS`（`DS`） → **极轴追踪**设置增量角（如 30°）及附加角。可选绝对角或相对上一线段测量。

- 沿显示的路径移动，键入长度即可直接输入距离。极轴追踪在引导线之间仍允许自由移动。

![正交 / F8 · 极轴追踪 / F10 · 双路径 / F11](./assets/controls.svg)

- 开启执行对象捕捉 (**F3**) 和对象捕捉追踪 (**F11**)。在捕捉标记上稍停，出现小加号后移开，不要单击。

- 获取第二点，在两条对齐路径的交点单击。再次悬停于已标记点可取消获取。

- `POLARMODE` 的位值 2 允许对象捕捉追踪采用极轴角，位值 8 要求按 **Shift** 获取点，关闭自动获取。
