---
name: autocad-data-extraction
title: "数据提取到表格与 CSV"
description: "按属性分组，保留计数并跨图复用提取设置。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["数据提取", "DATAEXTRACTION", "DX", "DXEX", "CSV"]
sources:
  - title: "AutoCAD · DATAEXTRACTION（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-5A39FFE8-10AC-4AE5-8EF4-D097C8261D1A.htm"
  - title: "AutoCAD · 关于数据提取"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-B0D32260-45E3-4643-B574-7F6C31579B68.htm"
  - title: "AutoCAD · 关于输出提取的数据"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-39165928-A505-464B-8536-5817BA9DEC27.htm"
  - title: "AutoCAD · 关于更新提取数据"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-A4B8BDF9-5DDA-48F6-B535-B8801A66871E.htm"
  - title: "AutoCAD · 您尝试过吗：属性提取"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-DidYouKnow/files/GUID-D9FCC3B0-AD0B-49CD-9A64-D3A2CE682903.htm"
---

# 数据提取到表格与 CSV

Windows **插入 → 链接和提取 → 提取数据**运行 `DATAEXTRACTION`（`DX`）。新建提取并将 AutoCAD 2026 设置保存为 `.dxex`。

- **定义数据源**可选对象、图形或文件夹。在设置中检查嵌套块和外部参照是否计入。

- **选择对象**过滤块名和对象类型。**选择特性**将属性标记、几何信息或图形字段添加为列。

![原始行 / A、A、B · 分组 / A × 2 · 表格与 CSV](./assets/controls.svg)

- 在**优化数据**中先移除唯一的位置列，再**合并相同的行**。启用**显示计数列**保留数量。

- **选择输出**可选图内表格、外部 CSV 或两者。在需要时选表格样式，完成后指定插入点。

- 源数据更改后更新关联表格。重新输出 CSV 获取新快照。Mac 的**计数**可统计当前图形，完整提取向导在 Windows 使用。
