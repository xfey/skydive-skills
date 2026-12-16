---
name: autocad-transmittal
title: "电子传递依赖文件与路径"
description: "将链接图形、图像、打印样式表和所需字体一起打包。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["传递设置", "ETRANSMIT", "ZIP", "XREF"]
sources:
  - title: "AutoCAD · ETRANSMIT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-413A58AD-C86F-432F-A4AC-A2737237001A.htm"
  - title: "AutoCAD · “修改传递设置”对话框"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-9A2F96E5-34D1-4504-A5F3-54BCD410041D.htm"
  - title: "AutoCAD · 打包要传递的图形"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-DidYouKnow/files/GUID-DD451786-5D5A-42A5-92D5-943CE9D66016.htm"
  - title: "AutoCAD for Mac · ETRANSMIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-413A58AD-C86F-432F-A4AC-A2737237001A.htm"
---

# 电子传递依赖文件与路径

`ETRANSMIT`（`ZIP`）在 Windows 打开**创建传递**，Mac 用 **File → Package Drawing** 打开打包对话框。收集依赖项前先保存主图。

- 展开文件树。查看嵌套 DWG、光栅图像、PDF 参考底图及页面设置实际引用的 CTB 或 STB。用 `XREF` 修复缺失路径。

- Windows **传递设置 → 修改**选择 ZIP 或文件夹输出。组织文件夹结构可维持相对链接。平铺到同一文件夹可能发生重名。

![主图与参照 · 图像、CTB 与 SHX · ZIP / 相对路径](./assets/controls.svg)

- 按需启用**包含字体**并核对报告中所需的 SHX 文件。用**添加文件**补入可分发资源。需要时包含已卸载的文件参照。

- 需要可重载的 DWG 时取消**绑定外部参照**。绑定会嵌入定义。生成传递包前在报告中查看未解析项。
