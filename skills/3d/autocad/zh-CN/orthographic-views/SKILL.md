---
name: autocad-orthographic-views
title: "平面摄影块与工程投影视图"
description: "生成固定二维投影或由模型派生的一组布局视图。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["投影视图", "FLATSHOT", "FSHOT", "VIEWBASE", "VIEWPROJ", "VIEWEDIT"]
sources:
  - title: "AutoCAD · FLATSHOT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-746F10D2-7CFD-412D-B51F-33574C773B95.htm"
  - title: "AutoCAD · VIEWBASE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-E0F79E2F-8838-4470-B8D0-8626343A22D2.htm"
  - title: "AutoCAD · VIEWPROJ（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-DC444927-6392-4F3C-88FC-33BBDF9AC464.htm"
  - title: "AutoCAD · VIEWEDIT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-3DAE7BC9-8F39-484F-B0F8-C039510E4F22.htm"
  - title: "AutoCAD for Mac · FLATSHOT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-746F10D2-7CFD-412D-B51F-33574C773B95.htm"
---

# 平面摄影块与工程投影视图

两平台用 `FLATSHOT`（`FSHOT`）沿当前观察方向投影可见三维实体、曲面和网格。正投影应选平行的前、顶或侧视图。

- 在**平面摄影**中指定前景线与遮挡线的颜色和线型。隐藏边可设虚线或关闭。将结果作为块插入当前 UCS 的 XY 平面。

- 该块是静态快照。模型修改后重新运行 `FLATSHOT` 并替换原块以更新投影。

![模型 / 平行投影 · 平面摄影 / 块 · 基础视图与投影视图](./assets/controls.svg)

- Windows **布局 → 创建视图 → 基础 → 从模型空间**执行 `VIEWBASE`。指定模型对象、方向、比例和隐藏线，再在布局放置基础视图。

- `VIEWPROJ` → 选父视图 → 水平或竖向拖出对齐视图，斜向拖出等轴测视图。逐个单击放置，按 **Enter** 完成。用 `VIEWEDIT` 改视图特性。
