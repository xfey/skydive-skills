---
name: autocad-excel-links
title: "Excel 数据链接与回写"
description: "链接工作表区域，选择表格的数据更新方向。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Excel 数据链接", "DATALINK", "DL", "TB", "DLU", "DATALINKUPDATE", "TABLE"]
sources:
  - title: "AutoCAD · DATALINK（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-E6AD1DCE-6A0A-4714-808E-FA4D895C2E7B.htm"
  - title: "AutoCAD · “新建 Excel 数据链接”对话框"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-A9C8C253-C947-4C17-BDE8-911FD3360FF5.htm"
  - title: "AutoCAD · DATALINKUPDATE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-1F8FE1F0-5229-4A5C-B69F-DA47CC9C25A9.htm"
  - title: "AutoCAD for Mac · DATALINK (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-078D2728-6380-4F9F-886C-68324BA413BB.htm"
  - title: "AutoCAD for Mac · DATALINKUPDATE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-65D36175-133C-4403-B9F5-1D29D3EDE4B0.htm"
---

# Excel 数据链接与回写

Windows 用 `DATALINK`（`DL`）打开**数据链接管理器**，选**创建新的 Excel 数据链接**，命名后定位工作簿。Mac **Insert → Data Link** 先选文件。

- 链接 Excel 工作簿时使用已安装的 Excel。选择工作表、命名范围或矩形区域（如 `B2:E20`）。设置路径类型并预览。

- 选择持续同步 Excel 格式或只在首次输入格式。`TABLE`（`TB`） → **自数据链接**插入链接单元。

![Excel / 源文件 · 更新 → DWG · 回写 → Excel](./assets/controls.svg)

- `DATALINKUPDATE`（`DLU`） → **更新数据链接**从源文件读入修改。可针对选定表格、指定链接或全部链接。

- 反向更新需启用**允许写入源文件**，并在编辑前解锁链接单元内容。**写入数据链接**将选定表格的改动回写外部文件。
