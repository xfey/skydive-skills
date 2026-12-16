---
name: powertoys-zones-displays
title: "为显示器和虚拟桌面分配 FancyZones 布局"
description: "按工作区指定布局，并在拖动窗口过程中切换自定义布局。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["FancyZones", "虚拟桌面", "快速切换布局"]
sources:
  - title: "FancyZones · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/fancyzones"
  - title: "AppliedLayouts.cpp · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/fancyzones/FancyZonesLib/FancyZonesData/AppliedLayouts.cpp"
---

# 为显示器和虚拟桌面分配 FancyZones 布局

按工作区指定布局，并在拖动窗口过程中切换自定义布局。

1. 用 **Win+Ctrl+←/→** 切换虚拟桌面。按 `` Win+Shift+` ``，选择显示器，再单击布局应用。双击可应用并关闭。

2. 在各桌面和显示器上分别设置。在编辑器中为新接入的横屏和竖屏指定默认布局。

3. 在 **PowerToys 设置 > FancyZones** 中，在所有显示器上显示分区可同时看到各屏目标。允许分区跨显示器则合并工作区，要求各屏 DPI 缩放比例相同。

![切换桌面 — Win + Ctrl + → → 指定屏幕 — 选取布局 → 快速切换 — Win+Ctrl+Alt+1](./assets/diagram.svg)

4. 启用**快速布局切换**，编辑自定义布局并分配数字。**Win+Ctrl+Alt+数字** 可在活动屏幕应用布局，拖动中也有效。

5. 启用拖动时用滚轮切换布局后，在分区可见时滚动。有至少两个已编号布局时按数字顺序轮换，否则按编辑器顺序轮换全部自定义布局。
