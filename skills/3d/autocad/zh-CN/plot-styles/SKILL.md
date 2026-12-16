---
name: autocad-plot-styles
title: "CTB、STB、淡显与打印样式转换"
description: "按索引色或名称映射打印线宽并转换图形模式。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["淡显", "CTB", "STB", "PSTYLEMODE", "CONVERTCTB", "CONVERTPSTYLES", "PAGESETUP", "PLOT"]
sources:
  - title: "AutoCAD · PSTYLEMODE（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-2D0D1C41-60E6-4FD0-AB63-28475EE82633.htm"
  - title: "AutoCAD · “表视图”和“表格视图”选项卡（打印样式表编辑器）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-EA164540-48C9-4C85-8EDB-55975D89F22A.htm"
  - title: "AutoCAD · CONVERTCTB（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-4386F6C6-CE6D-4C62-8EC3-E68B8738E537.htm"
  - title: "AutoCAD · CONVERTPSTYLES（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-3A68A211-1E6C-4A71-8503-62722A1155A6.htm"
  - title: "AutoCAD for Mac · About Plot Style Tables"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-2FD01085-DDD8-49D2-A910-E63EA45A7FED.htm"
---

# CTB、STB、淡显与打印样式转换

`PSTYLEMODE` 为只读。1 表示颜色相关 **CTB**，0 表示命名 **STB**。在 `PAGESETUP` 或 `PLOT` 选择对应表并启用**按样式打印**。

- CTB 使用 AutoCAD 颜色索引 1–255。按索引色设置映射，真彩色可能绕过预期的单色映射。

- STB 可为图层或对象指定与颜色无关的命名样式。**普通**保留对象特性，随层采用图层的命名样式。

![CTB / 索引 · STB / 名称 · 淡显 / 30–100](./assets/controls.svg)

- 在**打印样式表编辑器**指定**线宽**或使用对象线宽。**淡显**从 0（白色）到 100（全浓度）。要淡显需启用抖动。

- Windows 用 `CONVERTCTB` 创建带颜色映射的 STB 副本。在 CTB 图形中执行 `CONVERTPSTYLES` 并选择转换后的表。

- 反向转换会拆离命名样式，需为布局重新指定 CTB。Mac 可使用两类样式表打印，图形模式转换在 Windows 完成。
