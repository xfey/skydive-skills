---
name: autocad-selection-windows
title: "窗口、窗交、多边形与套索选择"
description: "按完整包含或相交规则确定选择集。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["圈交", "SELECT", "PICKAUTO", "WP", "CP", "W", "C", "套索"]
sources:
  - title: "AutoCAD · SELECT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-0DD5DA73-9DC5-4424-8FED-7BBE3BE52A4D.htm"
  - title: "AutoCAD · PICKAUTO（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-7BAAA374-8409-4296-B520-C5355941C836.htm"
  - title: "AutoCAD · 关于选择多个对象"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-531FB60D-833B-4813-927A-42275CF6777D.htm"
  - title: "AutoCAD for Mac · About Selecting Multiple Objects"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-531FB60D-833B-4813-927A-42275CF6777D.htm"
---

# 窗口、窗交、多边形与套索选择

在**选择对象**提示下单击空白处，再指定另一角点。默认从左向右为**窗口**（蓝色实框），从右向左为**窗交**（绿色虚框）。

- 输入 `W` 要求完整包含，输入 `C` 也选中与边界相交的对象，与拖动方向无关。两者都包含框内对象。

- `WP` 为圈围，`CP` 为圈交。依次单击角点，避免自交，按 **Enter** 闭合。

![完整包含 / W · 包含与相交 / C · 仅穿过 / F](./assets/controls.svg)

- `F` 绘制开放的**栏选**路径。只选中路径穿过的对象，绕过的对象不会入选。

- 启用 `PICKAUTO` 位值 4 后，在空白处按住拖动可用套索。拖动中按**空格**切换窗口、窗交和栏选。

- `R` 切换为删除选项，`A` 恢复添加。按 **Enter** 完成。下次提示选择时用 `P` 调用上一个选择集。
