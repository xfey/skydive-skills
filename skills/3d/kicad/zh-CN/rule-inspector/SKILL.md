---
name: kicad-rule-inspector
title: "间距解析与约束解析报告"
description: "从实际生效的间距或线宽反查设计规则。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "间距解析", "约束解析", "DRC", "孔间距"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 间隙和约束解析"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#clearance-and-constraint-resolution"
  - title: "KiCad 9.0 · PCB 编辑器 · 约束子句"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#constraint_clauses"
---

# 间距解析与约束解析报告

在 PCB 编辑器选择两个铜箔对象，使用**检查 → 间距解析**。单个对象则使用**检查 → 约束解析**。

- **间距**逐层解析。查看所需间距及规则来源。位于不同且无重叠铜层的对象可能不受普通铜间距约束。

- **孔间距**从钻孔边缘计算，铜间距从焊环边缘计算。因此选择过孔可能显示多种限制。

![孔与焊环、铜间距、生效规则](./assets/controls.svg)

- **约束**列出适用的最小、最佳和最大线宽等值。与按 **E** 查看或设置的线宽比较。

- 在 **DRC 结果**中可通过相关违规的右键菜单打开同类报告。修改网络类优先级或自定义规则次序后重新解析。
