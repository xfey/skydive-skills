---
name: autocad-stretch-selection
title: "窗交顶点拉伸"
description: "仅移动选中的端点并保持相邻段连接。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["窗交选择", "STRETCH", "S", "SELECT", "CP"]
sources:
  - title: "AutoCAD · STRETCH（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-F000A502-D39E-4D31-A8E2-4A626473FB72.htm"
  - title: "AutoCAD · SELECT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-0DD5DA73-9DC5-4424-8FED-7BBE3BE52A4D.htm"
  - title: "AutoCAD · “拉伸”和“拉长”命令"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-DidYouKnow/files/GUID-19FDC9E4-049E-40BA-AB6D-58A4C2557570.htm"
  - title: "AutoCAD for Mac · STRETCH (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-1FF89EA7-6A5B-4168-B0CF-D62825BBB57E.htm"
---

# 窗交顶点拉伸

`STRETCH`（`S`）位于**常用 → 修改 → 拉伸**（Mac **Modify → Stretch**），按窗交范围确定移动的顶点。

- 从右向左窗交或输入 `C`。将要移动的端点框入，固定端点留在框外。

- 用 `CP` 圈交不规则范围。若某段穿过多边形却没有顶点落入其中，就没有可移动的端点。

![框入一端 · 框入两端 · 无端点入框](./assets/controls.svg)

- 完全框入或单独点选的对象整体移动。窗交圆或块的外轮廓无法将其拉长。

- 按 **Enter** 后拾取基点，输入 `@25,0` 将框内点沿 UCS 的 X 轴移动 25。基点不必位于边界上。

- 另一区域需独立位移时再次运行 `STRETCH`。框住整个对象会产生平移。
