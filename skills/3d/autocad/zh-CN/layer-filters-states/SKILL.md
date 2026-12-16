---
name: autocad-layer-filters-states
title: "图层过滤器与图层状态"
description: "动态限制图层列表，或恢复一组命名设置。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["图层状态管理器", "LAYERSTATE", "LAS", "LA", "Layer Filter", "图层过滤器"]
sources:
  - title: "AutoCAD · LAYERSTATE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-F1453A4F-C184-40D9-9EE1-E1149812501A.htm"
  - title: "AutoCAD · 图层状态管理器"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-3E0F662B-226F-4A27-B5BB-D15252CC994C.htm"
  - title: "AutoCAD · 您尝试过吗：创建和应用图层过滤器"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-DidYouKnow/files/GUID-46F22B6E-D087-4AB4-8D4F-580E0E75FAD3.htm"
  - title: "AutoCAD · 图层特性管理器"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-B297EBD9-D68C-47E1-87CE-1B3798496599.htm"
  - title: "AutoCAD for Mac · LAYERSTATE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-2BD44182-CA38-40E4-8ECD-F7D478D4B650.htm"
---

# 图层过滤器与图层状态

Windows 用 `LA` 展开过滤器树。**新特性过滤器**在列表变化时按图层名称和特性重新匹配。

- 名称栏用 `A-*` 匹配前缀。同一行条件须同时满足，多行之间满足任一行即可。

- **新建组过滤器**接收手动拖入的图层行。选择过滤器只改变列表，图形可见性保持原样。

![特性 / A-* · 编组 / 手选 · 状态 / 恢复](./assets/controls.svg)

- 两平台运行 `LAYERSTATE`（`LAS`）打开**图层状态管理器**。用**新建**为当前图层设置命名保存。

- 指定要恢复的特性。只恢复开关和冻结/解冻可保留后续颜色修改。在视口内可选择应用视口替代。

- **输出**写入 `.las` 文件。在另一图形中**输入**状态，再执行恢复以应用设置。
