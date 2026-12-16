---
name: kicad-grid-origins
title: "栅格捕获与坐标原点"
description: "设置放置步距，区分栅格、相对坐标与制造输出原点。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "栅格原点", "捕获", "钻孔原点", "相对坐标"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 栅格和捕捉"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#grids-and-snapping"
  - title: "KiCad 9.0 · PCB 编辑器 · 栅格设置"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#grid_settings"
  - title: "KiCad 9.0 · PCB 编辑器 · 原点和轴"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#原点和轴"
---

# 栅格捕获与坐标原点

使用 PCB 编辑器顶部的**栅格**选择器或右键菜单的**栅格**。按 **N** 和 **Shift+N** 向相反方向循环切换间距。

- **栅格重写**按对象指定间距。启用后，封装可以使用比走线更粗的栅格。

- **放置 → 栅格原点**可平移栅格。布线时按住 **⌘**（Windows/Linux 为 **Ctrl**）暂时关闭栅格捕获，按住 **Shift** 暂时关闭对象捕捉。

![栅格原点、相对位移、输出原点](./assets/controls.svg)

- 按**空格**将光标处的相对距离读数归零，建立临时测量基准，不移动对象。

- 用**放置 → 钻孔/定位 文件原点**指定可选输出基准。在绘制、钻孔和定位导出中统一选择它，保持各文件对齐。
