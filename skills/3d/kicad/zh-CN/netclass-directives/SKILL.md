---
name: kicad-netclass-directives
title: "网络类指令标签与原理图规则域"
description: "为网络、总线或局部区域指定布线规则并保留信号名称。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "指令标签", "网络类", "规则域", "网络类优先级"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 在原理图中用图形方式分配网络类"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#netclass-directive"
  - title: "KiCad 9.0 · 原理图编辑器 · 用标签分配网络类"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#label-netclass"
  - title: "KiCad 9.0 · 原理图编辑器 · 在原理图配置中管理网络类"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#schematic-setup-netclasses"
  - title: "KiCad 8.0 · 原理图编辑器 · 在原理图中用图形方式分配网络类"
    url: "https://docs.kicad.org/8.0/zh/eeschema/eeschema.html#netclass-directive"
---

# 网络类指令标签与原理图规则域

在原理图编辑器的**文件 → 原理图配置 → 网络类**定义网络类，然后选择**放置 → 放置指令标签**。

- **网络类**作用于指令锚点接触的连线。将指令放到总线上可应用于其成员。

- **标签字段**也能分配网络类。按 **E** 编辑已有标签并设置网络类，将名称与分类保存在一起。

![单个网络、总线成员、规则域边界](./assets/controls.svg)

- KiCad 9 中用**绘制规则域**圈定连接，将指令附在边界上，作用于穿过或位于域内的连线、总线、标签和引脚。

- 9.0 多个网络类重叠时，逐项按**优先级**解析属性。8.0 每个网络只有一个网络类，应避免多重分配。
