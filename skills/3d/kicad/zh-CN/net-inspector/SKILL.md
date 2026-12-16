---
name: kicad-net-inspector
title: "网络检查的统计与布线长度"
description: "比较走线、过孔和分支对长度统计的影响。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "网络检查", "走线长度", "过孔长度", "网络分组"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 网络检查"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#net-inspector"
  - title: "KiCad 9.0 · PCB 编辑器 · 网络分组"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#grouping_nets"
  - title: "KiCad 9.0 · PCB 编辑器 · 网络检查与长度调整的差异"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#differences_between_net_inspector_and_length_tuner"
---

# 网络检查的统计与布线长度

在 PCB 编辑器打开**视图 → 面板 → 网络检查**。选中网络行，将统计数据与高亮铜箔对应。

- **列**分别显示焊盘数、过孔数、走线长度、过孔长度及总长。单击列标题排序，查找长网络或意外过孔。

- 按网络类**分组**可汇总相关网络。自定义名称模式可单独查看一组总线成员，无需修改网络类。

![分支求和、过孔跨度、长度报告](./assets/controls.svg)

- **总长**包含各分支和过孔的有效层间高度。调长工具沿点到点路径计算，并可能在分支处停止，两者读数可能不同。

- 保存**网络检查报告**会写出包含全部列和网络的 CSV，包括隐藏列和被筛掉的行。
