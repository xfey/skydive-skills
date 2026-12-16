---
name: autocad-boundary-regions
title: "边界检测与二维面域"
description: "从现有围合线提取轮廓，用面域差集扣孔。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["面域", "BOUNDARY", "BO", "REG", "REGION", "SUBTRACT", "DELOBJ"]
sources:
  - title: "AutoCAD · BOUNDARY（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-5072D0D0-5DB7-4649-8B2F-1FD5A3FA3643.htm"
  - title: "AutoCAD · REGION（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-ADD055CD-D351-424C-91F0-B8E5526B106C.htm"
  - title: "AutoCAD · SUBTRACT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-14872FC1-8827-4D3B-978E-20936F9A78E5.htm"
  - title: "AutoCAD for Mac · BOUNDARY (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-D7A1EA7A-D1FD-4275-9742-BC077B601363.htm"
---

# 边界检测与二维面域

`BOUNDARY`（`BO`）打开**边界创建**（Mac **Draw → Boundary**）。**多段线**便于编辑轮廓，**面域**适合平面布尔运算。

- 密集线条中用**边界集 → 新建**限制候选对象。拾取内部点，结果对象与原边线重叠。

- 启用**孤岛检测**可提取嵌套轮廓。关闭后只追踪外环，忽略内部对象。

![拾取内部点 / BO · 独立面域 · 减去内环](./assets/controls.svg)

- `REGION`（`REG`）直接接受选中的共面闭合环。每个有效环产生独立面域，自交曲线无效。

- `DELOBJ=0` 在转换时保留源曲线。若仅俯视时轮廓闭合，应检查端点 Z 值。

- `SUBTRACT` → 选外面域 → **Enter** → 选孔面域 → **Enter**。结果为扣孔后的净面域。
