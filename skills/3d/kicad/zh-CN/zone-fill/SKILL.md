---
name: kicad-zone-fill
title: "覆铜区边界、填充与死铜"
description: "控制敷铜区边界如何生成绕开焊盘和走线的连通铜箔。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "敷铜区", "填充所有填充区", "死铜移除", "B"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 使用敷铜"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#working-with-zones"
  - title: "KiCad 9.0 · PCB 编辑器 · 管理填充区"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#managing_zones"
---

# 覆铜区边界、填充与死铜

在 PCB 编辑器按 **⌥Z**（Windows/Linux 为 **Ctrl+Shift+Z**）使用**放置 → 绘制填充区**。单击首个角点设置层和网络。

- 回到起点或双击末点**闭合**多边形。按 **B** 填充所有填充区。移动边界后应重填以更新铜箔。

- **间距**使填充避开其他网络，**最小宽度**会移除过窄铜颈。两者均可能导致铜箔无法到达焊盘。

![填充边界、覆铜结果、孤立死铜](./assets/controls.svg)

- **死铜移除**可保留、删除或按面积筛选孤立铜箔。整个填充区都没有电气连接时，孤岛会保留。

- 按 **⌘B**（Windows/Linux 为 **Ctrl+B**）移除填充并保留边界。仅切换外框显示只影响可见性。按 **B** 重建铜箔。
