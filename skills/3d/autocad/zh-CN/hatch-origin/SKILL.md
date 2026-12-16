---
name: autocad-hatch-origin
title: "图案比例、填充原点与渐变色"
description: "使相邻边界内的重复图案对齐，设定渐变方向与颜色。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["设定原点", "GRADIENT", "H", "HE", "GD", "HATCHEDIT", "HATCH"]
sources:
  - title: "AutoCAD · GRADIENT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-1AE69094-DFEF-4361-9B1D-E3F5448CCB02.htm"
  - title: "AutoCAD · “图案填充创建”功能区上下文选项卡"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-CF9C88AB-CD49-44A4-8A85-C26F60B828DA.htm"
  - title: "AutoCAD · HATCHEDIT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-2424838A-4B9D-4577-84E7-AE7949DA31AF.htm"
  - title: "AutoCAD for Mac · HATCH (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-1842ECE0-F4C5-4AFE-9B33-0C9E04CD5DFA.htm"
---

# 图案比例、填充原点与渐变色

`HATCH`（`H`）→ **图案**选择填充图案或实体填充。Mac 用 **Draw → Hatch**。`HATCHEDIT`（`HE`）修改已有填充。

- 增大**比例**可拉大重复间距。**角度**相对图案定义旋转。用户定义图案可直接设置间距。

- **原点 → 设定原点**指定对齐位置。相邻填充采用相同比例、角度与原点，可使图案跨边界连续。

![原点不同 · 共用原点 · 双色渐变](./assets/controls.svg)

- **特性匹配**可采用源填充原点或保留当前原点，错列图案尤其受此选项影响。

- `GRADIENT`（`GD`）可使用单色明暗变化或双色混合。选渐变分布，指定**角度**，切换**居中**改变过渡位置。
