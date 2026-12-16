---
name: autocad-layer-isolation
title: "图层漫游、隔离与点选冻结"
description: "临时查看图层内容，或只显示点选对象所在的层。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["图层漫游", "LAYWALK", "LAYISO", "LAYUNISO", "LAYFRZ"]
sources:
  - title: "AutoCAD · LAYWALK（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-5682CC98-D131-43B0-9E46-3A403E6FC087.htm"
  - title: "AutoCAD · LAYISO（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-E24B9866-9538-43BF-A3DF-AA7E2341C624.htm"
  - title: "AutoCAD · LAYUNISO（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-0795CBC9-7A9D-4A36-B49E-244C146FF6EA.htm"
  - title: "AutoCAD · LAYFRZ（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-E7DB1E23-EB54-4DB7-B168-7725DFE6F100.htm"
  - title: "AutoCAD for Mac · LAYISO (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-E24B9866-9538-43BF-A3DF-AA7E2341C624.htm"
---

# 图层漫游、隔离与点选冻结

Windows `LAYWALK`（**图层漫游**）从列表预览图层。多选名称可同时查看。启用**退出时恢复**可返回原显示。

- `LAYISO` 点选要保留的图层上的对象。Mac 用 **Window → Properties Inspector → Isolate Layer**。

- **设置 → 关**隐藏其他图层。布局中选**视口冻结**可局部隔离。**锁定和淡入**保留其他图层用于捕捉。

![拾取中间层 · 保留 / LAYISO · 隐藏 / LAYFRZ](./assets/controls.svg)

- `LAYUNISO` 还原上次隔离。全部打开或解冻可能使隔离前已隐藏的层也显示出来。

- `LAYFRZ` 的拾取逻辑相反，点选要隐藏的层。**设置 → 视口**可选全局冻结或局部视口冻结。

- 拾取嵌套对象前查看**块选择**，**图元**冻结内部对象所在层，**无**冻结包含块或外部参照的层。
