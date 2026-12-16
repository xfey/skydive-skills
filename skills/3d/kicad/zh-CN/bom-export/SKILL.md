---
name: kicad-bom-export
title: "物料清单分组导出与格式预设"
description: "从原理图导出含装配数量和采购字段的 CSV 或 TSV。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "物料清单", "BOM", "CSV", "格式预设"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 生成物料清单"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#bom-export"
  - title: "KiCad 9.0 · 原理图编辑器 · BOM 内容"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#bom_内容"
  - title: "KiCad 9.0 · 原理图编辑器 · BOM 格式"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#bom_format"
  - title: "KiCad 8.0 · 原理图编辑器 · 生成物料清单"
    url: "https://docs.kicad.org/8.0/zh/eeschema/eeschema.html#bom-export"
---

# 物料清单分组导出与格式预设

在原理图编辑器选择**工具 → 生成物料清单**。8.0 和 9.0 均会打开符号字段表的导出页。

- 在**编辑**页设定可见列与顺序，加入位号、数量、值、封装及料号。按采购标识分组，避免不同物料合并。

- **从 BOM 中移除**控制是否列入清单。DNP 是独立装配属性，可用表格筛选控制是否导出未装配行。

![字段、分组计数、CSV 输出](./assets/controls.svg)

- **BOM 预设**保存字段可见性、分组和排序。格式预设控制字段分隔符、引号及连续位号写法。

- 在**导出**页预览原始内容。检查含逗号的字段，选择 CSV 或 TSV 并指定文件名。仅从 PCB 导出的 BOM 字段和格式选项较少。
