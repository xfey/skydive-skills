---
name: autocad-layout-spaces
title: "模型空间、图纸空间与布局视口"
description: "在图纸上布置原尺寸模型的多个独立实时视图。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["图纸空间", "LAYOUT", "LO", "MV", "MS", "PS", "MSPACE", "PSPACE", "MVIEW"]
sources:
  - title: "AutoCAD · LAYOUT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-BCE3AD90-9DE0-488C-9CA4-5FDB9401DCE0.htm"
  - title: "AutoCAD · MSPACE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-4FFCC0F6-ACA4-4C14-90BA-15A04E5ECA80.htm"
  - title: "AutoCAD · PSPACE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-38E17265-2CF0-4A9F-8DF5-BC6A317C3683.htm"
  - title: "AutoCAD · MVIEW（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-731B2752-B9E2-443E-816A-9B4851296455.htm"
  - title: "AutoCAD for Mac · MVIEW (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-75E08254-011D-47BE-8A2F-AFF27248436B.htm"
---

# 模型空间、图纸空间与布局视口

在**模型**中按实际大小绘制。选择命名布局或用 `LAYOUT`（`LO`） → **新建**。每个布局拥有独立的图纸空间和页面设置。

- 图纸空间按打印大小放置图纸元素。`MVIEW`（`MV`）创建通向同一模型的窗口。Mac 可在布局中右击 → **New Viewport**。

- 双击视口内部或运行 `MSPACE`（`MS`）进入模型空间，边框变粗。未锁定时缩放和平移作用于该视图。

![模型 / 1:1 · 图纸 / 双视口 · 激活 / MSPACE](./assets/controls.svg)

- 模型修改会反映在所有显示该对象的视口中。各视口可独立保存方向、放大倍数与图层替代。

- 双击视口外部或用 `PSPACE`（`PS`）编辑图纸对象和视口边界。删除视口只移除该视图，模型仍保留。
