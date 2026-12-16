---
name: kicad-footprint-anchor
title: "新建封装、定位锚点与装配属性"
description: "设置库封装原点与制造类型，使其用于电路板定位和导出。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["封装编辑器", "新建封装", "封装向导", "封装锚点", "安装类型"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 新建封装"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#creating_a_new_footprint"
  - title: "KiCad 9.0 · PCB 编辑器 · 封装属性"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#footprint-attributes"
  - title: "KiCad 9.0 · PCB 编辑器 · 封装向导"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#footprint-wizards"
---

# 新建封装、定位锚点与装配属性

在封装编辑器选择可写库，使用**文件 → 新建封装**。参数化系列可使用工具栏的**封装向导**。

- 用**向导参数**指定焊盘、间距及封装尺寸。检查预览并将结果传入编辑器继续修改。

- 按 **⌘⇧N**（Windows/Linux 为 **Ctrl+Shift+N**）启用**放置封装锚点**。单击所需原点，品红色十字表示定位用的局部零点。

![焊盘排列、局部零点、安装类型](./assets/controls.svg)

- **封装属性**设置库内名称和类型。贴片、通孔和未指定类型会影响新增焊盘默认值、统计和定位文件筛选。

- **位号和值**初始位于锚点。将字段定位在合适层并保存封装。复用前核对一号焊盘相对于原点的坐标。
