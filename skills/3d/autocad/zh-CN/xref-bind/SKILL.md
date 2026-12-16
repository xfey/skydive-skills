---
name: autocad-xref-bind
title: "外部参照绑定与插入的命名规则"
description: "嵌入 DWG 并选择保留或合并依赖名称。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["绑定", "XREF", "XR", "ZIP", "ETRANSMIT"]
sources:
  - title: "AutoCAD · XREF（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-7DD70C3C-B8AD-40F1-8A69-5D1EECEAB013.htm"
  - title: "AutoCAD · 关于存档带有外部参照的图形（绑定）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-1BC15FC3-D900-4293-B210-BFC3B9C088BC.htm"
  - title: "AutoCAD · “绑定外部参照”对话框/“DGN 参考底图”对话框"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-E3039A04-4524-462B-AA27-E5F7DE8C4E9E.htm"
  - title: "AutoCAD for Mac · About Archiving Drawings with Xrefs (Binding)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-1BC15FC3-D900-4293-B210-BFC3B9C088BC.htm"
---

# 外部参照绑定与插入的命名规则

在 `XREF`（`XR`，Mac **⌘7**）选已解析的 DWG 参照，执行**绑定**。对话框中的两种方式都将参照转为本地块。

- 依赖图层带参照名前缀，例如 `A|Grid`，可与主图的 `Grid` 层并存。

- **绑定**将分隔符改为带编号的前缀，例如 `A$0$Grid`。独立定义保留各自特性。

![链接名称 · 绑定 / 分开 · 插入 / 合并](./assets/controls.svg)

- **插入**去掉限定前缀。遇到重名时采用主图定义，随层颜色、线型或命名样式可能改变外观。

- 嵌入块不再从源文件重载。需保留链接时用 `ETRANSMIT`（`ZIP`）一同传递主图与参照。
