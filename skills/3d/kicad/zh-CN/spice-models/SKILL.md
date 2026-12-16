---
name: kicad-spice-models
title: "SPICE 模型选择与引脚映射"
description: "绑定内置或外部仿真模型，将符号引脚映射到模型端口顺序。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "SPICE", "仿真模型", "引脚分配", "ngspice"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 分配模型"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#simulation-model-editor"
  - title: "KiCad 9.0 · 原理图编辑器 · 外部模型"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#sim-library"
  - title: "KiCad 9.0 · 原理图编辑器 · 引脚分配"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#simulation-pin-assignment"
---

# SPICE 模型选择与引脚映射

选中原理图符号，按 **E** 打开**仿真模型**。仿真模型编辑器决定写入仿真网表的内容。

- 使用**内置的 SPICE 模型**可直接编辑器件参数。简单无源器件可依据位号和数值推断模型。

- 选择**来自文件的 SPICE 模型**时，若库中有多个定义，需选择正确的模型或子电路名称。

![符号、引脚顺序、SPICE 模型](./assets/controls.svg)

- 在**引脚分配**中把符号编号映射到模型端口。即使引脚连续编号，也要按 `.SUBCKT` 声明的顺序核对。

- 在**检查 → 仿真工具**中查看 SPICE 网表。核对节点顺序和参考节点 `0`。原生 SPICE 记法中 `m` 表示毫，`Meg` 表示兆。
