---
name: autocad-area-measure
title: "快速测量与净面积"
description: "动态读取距离，累加封闭面积并扣除开口。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["净面积", "AREA", "MEA", "AA", "MEASUREGEOM"]
sources:
  - title: "AutoCAD · AREA（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-0591351F-8750-425C-9F1C-98B1C73D9D55.htm"
  - title: "AutoCAD · MEASUREGEOM（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-5D5B0EE1-DD90-47AE-8A55-642FBFF5E4E4.htm"
  - title: "AutoCAD for Mac · MEASUREGEOM (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-5D5B0EE1-DD90-47AE-8A55-642FBFF5E4E4.htm"
---

# 快速测量与净面积

`MEASUREGEOM`（`MEA`）位于**常用 → 实用工具 → 测量**（Mac **Tools → Inquiry**），可选**快速**、距离、半径、角度、面积和体积。

- 在世界 UCS、二维线框的平面视图中用**快速**。悬停边线附近读取尺寸，单击封闭区域内部得到面积和周长。

- 用 **Shift+单击** 增减高亮区域并更新合计。需指定端点时用**距离**并捕捉两点。

![总面积 / 100 × 60 · 开口 / 20 × 20 · 净面积 / 5600](./assets/controls.svg)

- `AREA`（`AA`） → **对象**测量闭合多段线、圆或面域。开放多段线的面积按首尾直线封闭计算。

- 选**增加面积 → 对象**，选取外环并结束选择，再用**减去面积 → 对象**选取开口，读取累计值。

- 面积单位是图形单位的平方。mm² 除以 1,000,000 得 m²。长度显示精度不改变单位。
