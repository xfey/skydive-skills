---
name: fusion-project-include
title: "投影、相交与包含三维几何图元"
description: "选择平面投影、实际截线或空间参照，并修复丢失的投影链接。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["投影链接", "相交", "包含三维几何图元"]
sources:
  - title: "Autodesk Fusion · 投影几何图元并将其包含在草图中"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/SKT-SKETCH-CREATE-PROJECT-INCLUDE.htm"
  - title: "Autodesk Fusion · 将几何图元投影到草图平面上"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/GUID-850061C4-71F5-4418-AF9C-F0D232022F9C.htm"
  - title: "Autodesk Fusion · 相交几何图元"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/GUID-58ECBE5C-6220-4767-B3A9-06022C49A3E6.htm"
  - title: "Autodesk Fusion · 包含三维几何图元"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/SKT-INCLUDE-3D-GEOMETRY.htm"
  - title: "Autodesk Fusion · Fusion 键盘快捷键参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# 投影、相交与包含三维几何图元

打开**草图 → 创建 → 投影/包含**，各命令都会在当前草图中加入参照几何图元。

- **投影**（**P**）沿草图平面法向将几何图元投到平面。选**指定的实体**拾取单条边，选**实体**获取整体轮廓。

- **相交**只保留平面与选中对象相交的位置。斜边穿过平面得到点，实体穿过平面可得到闭合截面曲线。

![三种边参照方式](./assets/controls.svg)

- **包含三维几何图元**保留空间位置。需要将曲线映射至曲面时，选**投影到曲面**。

- 保留**投影链接**可关联更新。源边消失时，右键单击时间轴中的草图，选**管理丢失的投影**，用**重新链接**指定替代边，或**断开链接**保留当前形状。
