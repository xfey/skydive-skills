---
name: kicad-spice-analysis
title: "SPICE 分析选项卡、探针与调参"
description: "运行仿真，绘制节点或支路信号，调参时比较游标读数。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "仿真工具", "SPICE", "探针", "瞬态分析"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 运行仿真"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#运行仿真"
  - title: "KiCad 9.0 · 原理图编辑器 · 绘制结果"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#sim-plotted-results"
  - title: "KiCad 9.0 · 原理图编辑器 · 调整元件"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#调整元件"
---

# SPICE 分析选项卡、探针与调参

在已完成批注的原理图中打开**检查 → 仿真工具**。按 **⌘N**（Windows/Linux 为 **Ctrl+N**）使用**仿真 → 新建分析选项卡**。

- **OP** 求直流工作点，**DC** 扫描源，**AC** 需要小信号激励和频率范围，**TRAN** 需设置时间步长及终止时间。

- 按 **R** 运行当前选项卡。按 **P** 后单击原理图连线探测电压，或单击支持的器件引脚探测电流。

![信号、游标间隔、调整参数](./assets/controls.svg)

- 在曲线上启用**游标**读取 X、Y 坐标。两个游标的差值可表示时间间隔或电压变化。

- 按 **T** 为支持的元件添加调节滑块。工作簿保存分析设置，导出当前曲线为 CSV 可保留数值采样。
