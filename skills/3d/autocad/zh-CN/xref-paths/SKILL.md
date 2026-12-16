---
name: autocad-xref-paths
title: "外部参照附着、覆盖与路径"
description: "控制嵌套 DWG 传递，修复目录迁移后的链接。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["相对路径", "XREF", "XR", "XA", "XATTACH", "Overlay", "覆盖"]
sources:
  - title: "AutoCAD · XREF（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-7DD70C3C-B8AD-40F1-8A69-5D1EECEAB013.htm"
  - title: "AutoCAD · XATTACH（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-BFD18916-9DFE-4FFF-8C98-4AE38A50A7F3.htm"
  - title: "AutoCAD · 关于嵌套和覆盖参照的图形"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-0D7D1315-B58A-4BCD-9953-282FF578B144.htm"
  - title: "AutoCAD · 关于设置参照图形的路径"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-164C2548-91E6-476D-AFDF-6257340C2EE2.htm"
  - title: "AutoCAD for Mac · Set Paths to Referenced Drawings"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-5188114A-E5C3-49B0-B93B-08D15C7F8C1C.htm"
---

# 外部参照附着、覆盖与路径

`XREF`（`XR`）打开**外部参照**选项板（Mac **⌘7**，References Manager）。用**附着 DWG** 或 `XATTACH`（`XA`），指定插入点、比例与旋转。

- 若 B 附着 A，C 参照 B，则 A 传入 C。若 B 对 A 用**覆盖**，A 在 B 中可见但不传入 C。树状视图可查嵌套。

- **相对路径**以主图文件夹为起点。移动两文件时保留目录关系。**完整路径**记录全部驱动器或网络位置。

![附着 / C 可见 A · 覆盖 / A 止于 B](./assets/controls.svg)

- **无路径**只存文件名。同目录存放可避免搜索歧义。嵌套文件丢失时，在直接引用它的父图中修复路径。

- 比较**保存路径**和**找到位置**。浏览到实际文件，更新路径并**重载**。**卸载**保留链接，**拆离**移除链接。
