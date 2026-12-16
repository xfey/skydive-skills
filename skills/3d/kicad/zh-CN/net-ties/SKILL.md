---
name: kicad-net-ties
title: "网络结点焊盘组与跨网铜桥"
description: "在封装内部定义允许的短接，同时保留不同网络名称。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["封装编辑器", "网络结点", "焊盘组", "铜桥", "封装检查器"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 创建网络结点"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#net-ties"
  - title: "KiCad 9.0 · PCB 编辑器 · 间距重写和设置"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#clearance_overrides_and_settings"
  - title: "KiCad 9.0 · PCB 编辑器 · 检查封装"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#checking-footprints"
---

# 网络结点焊盘组与跨网铜桥

在**封装属性 → 间距重写和设置 → 网络结点(Net Ties)** 中按焊盘编号定义允许的连接。

- 使用**不同编号的焊盘**对应不同原理图引脚，使两侧分别保留各自的网络和网络类。

- **每行**填写一组，如 `1,2`。每个焊盘只能属于一组，各组必须保持隔离。

![独立网络、允许的铜桥、分组隔离](./assets/controls.svg)

- 用**铜箔**实际连接焊盘。可让焊盘重叠，或在封装内绘制接触两侧的铜形。只填分组不会产生导体。

- **封装检查器**会报告组内不存在或重复分组的焊盘。电路板 DRC 仍检查指定连接以外的短路。
