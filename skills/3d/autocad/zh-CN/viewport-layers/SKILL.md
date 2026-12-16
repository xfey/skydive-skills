---
name: autocad-viewport-layers
title: "视口图层替代与视口冻结"
description: "在各布局视口内独立控制同一模型的图层显示与特性。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["视口冻结", "VPLAYER", "LA", "LAYER", "VP Freeze", "视口颜色", "视口线型"]
sources:
  - title: "AutoCAD · VPLAYER（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-EB4DA3DA-5466-4D48-9AEC-6828B82BDEF9.htm"
  - title: "AutoCAD · 替代布局视口中的图层特性的步骤"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-C96B67FA-B992-4C49-BB72-FB3E44FFB6BC.htm"
  - title: "AutoCAD · 图层特性管理器"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-B297EBD9-D68C-47E1-87CE-1B3798496599.htm"
  - title: "AutoCAD for Mac · VPLAYER (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-EB4DA3DA-5466-4D48-9AEC-6828B82BDEF9.htm"
---

# 视口图层替代与视口冻结

双击布局视口内部。用 `LAYER`（`LA`）打开**图层特性管理器**，或在两平台用 `VPLAYER` 明确选择视口。

- **视口冻结**只在当前视口隐藏图层。全局冻结或关闭的层需先解冻并打开才能显示。

- **新视口冻结**为后续新建的视口提供默认值，原有视口设置保持不变。

![全局 / 随层 · 视口颜色与线型 · 视口冻结](./assets/controls.svg)

- **视口颜色**、**视口线型**和**视口线宽**在本视口替代全局值。对象对应特性需为 ByLayer（随层）。

- `VPLAYER` → **颜色**或**线型** → 值 → 图层名 → **当前**或**选择**，可在一个或多个视口应用替代。

- 右击替代单元格，删除当前视口中的该项替代即可恢复全局继承。手动改回原颜色仍保留替代。
