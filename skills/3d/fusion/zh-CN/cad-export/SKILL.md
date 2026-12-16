---
name: fusion-cad-export
title: "Fusion 归档、STEP、IGES 与草图 DXF"
description: "保留设计历史、交换边界几何形状，或输出平面切割轮廓。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["F3D", "F3Z", "STEP", "IGES", "DXF"]
sources:
  - title: "Autodesk Fusion · 导出设计"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Designs/files/ASM-EXPORT-DESIGN.htm"
  - title: "Autodesk Fusion · 将草图导出为 DXF"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/GUID-BC1A5C26-F7DC-499B-8411-5C191784BA3D.htm"
  - title: "Autodesk Fusion · 将展开模式导出为 DXF"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sheet-Metal/files/GUID-9C211F95-7739-460F-BCA4-100AF6A444A2.htm"
---

# Fusion 归档、STEP、IGES 与草图 DXF

在**文件 → 导出**中填写**名称**、选择**类型**和目标位置。根据接收软件所需的数据选择表示形式。

- 原生 **.f3d** 保留独立设计及其已记录的时间轴。包含外部参照的分布式设计使用 **.f3z** 一并打包关联设计。

- **STEP** 在 CAD 系统间传递实体和曲面，**IGES** 常用于曲面交换。两者传递已求解的几何形状，不携带 Fusion 草图约束和特征历史。

![文件携带的内容](./assets/controls.svg)

- 平面轮廓可在浏览器右键单击草图选**导出 DXF**。选择单位，并在**可见几何图元**中决定是否包括点、投影几何图元或构造几何图元。

- 钣金展开件先激活展开模式，再用其中的**导出 DXF**。该输出可将折弯中心线和范围线与切割轮廓分层。
