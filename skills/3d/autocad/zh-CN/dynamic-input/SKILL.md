---
name: autocad-dynamic-input
title: "动态输入与坐标前缀"
description: "在光标旁或命令行输入绝对点、位移和极坐标。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["动态输入", "DYNMODE", "DS", "DYNPICOORDS", "DSETTINGS", "F12", "@dx,dy", "@dist<angle"]
sources:
  - title: "AutoCAD · DYNMODE（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-1ED138FF-2679-45C4-9C2C-332A821C9D12.htm"
  - title: "AutoCAD · DYNPICOORDS（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-87D649DF-8474-4F55-806E-604906030B36.htm"
  - title: "AutoCAD · 使用“动态输入”的坐标输入"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-DidYouKnow/files/GUID-683349C0-E5C2-4E16-8846-5523E71172A9.htm"
  - title: "AutoCAD · 功能键参考"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-ACAA0279-047D-458E-889F-60BBFDD40489.htm"
  - title: "AutoCAD for Mac · DSETTINGS (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-22D029BC-354B-4D7D-B800-B5308C377D6C.htm"
---

# 动态输入与坐标前缀

**F12** 切换动态输入。用 `DSETTINGS`（`DS`） → **动态输入**（Mac **Tools → Drafting Settings**）。若 macOS 占用功能键，可配合 **Fn**。

- 命令行的 `30,20` 表示相对当前 UCS 原点的 X=30、Y=20。第三个分量指定 Z。首点通常采用绝对坐标。

- 指定首点后，指针输入默认用相对坐标。在工具提示中用 `#30,20` 强制绝对输入。`DYNPICOORDS` 设为 0 默认相对，1 默认绝对。

![绝对 / #30,20 · 相对 / @30,20 · 极坐标 / @20<90](./assets/controls.svg)

- `@dx,dy` 从上一点偏移。从 `10,10` 输入 `@30,20` 到达 `40,30`，负分量表示反向。

- `@dist<angle` 指定相对极坐标。默认角度下 `@20<90` 向上走 20。使用标注输入时先键入距离，按 **Tab** 再输入角度。

- `DYNMODE` 将指针输入 (1) 与标注输入 (2) 组合为 3。负值暂停并保留组合，0 关闭两者。
