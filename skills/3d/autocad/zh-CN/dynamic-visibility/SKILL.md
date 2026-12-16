---
name: autocad-dynamic-visibility
title: "动态块可见性状态"
description: "在同一定义中保存多组几何显示方案，逐实例切换。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["可见性状态", "BVSTATE", "动态块", "BVS", "BPARAMETER", "BEDIT", "BVHIDE", "BVSHOW", "BVMODE"]
sources:
  - title: "AutoCAD · BVSTATE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-D99B6173-7399-40D0-8EDF-F271025E4C43.htm"
  - title: "AutoCAD · 关于控制动态块中对象的可见性"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-B30B3B47-F93B-487E-998F-2E8C72D22CBD.htm"
  - title: "AutoCAD · BPARAMETER（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-E4460179-F0FC-4AC6-85D7-35B05D018D16.htm"
  - title: "AutoCAD for Mac · About Controlling the Visibility of Objects in Dynamic Blocks"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-B30B3B47-F93B-487E-998F-2E8C72D22CBD.htm"
---

# 动态块可见性状态

打开 `BEDIT`。用 `BPARAMETER` 添加**可见性**并错开放置夹点。每个定义支持一个可见性参数。

- `BVSTATE`（`BVS`）打开**可见性状态**。重命名初始状态，再新建第二种。可从全部显示、全部隐藏或沿用原状态开始。

- 将某状态置为当前。**设为不可见**（`BVHIDE`）隐藏当前状态中的选定方案，**设为可见**（`BVSHOW`）恢复显示。

![编辑器 / 全部 · 状态 A · 状态 B](./assets/controls.svg)

- 区分当前状态与所有状态。共有几何对象应在各状态显示。切换可见性无需另设动作。

- **可见性模式**（`BVMODE`）可在编辑时淡显隐藏对象，便于定位且不改变状态归属。

- 保存并关闭。在参照的三角夹点菜单选择状态，其他实例保留各自选择。
