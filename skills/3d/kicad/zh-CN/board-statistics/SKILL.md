---
name: kicad-board-statistics
title: "电路板尺寸、器件数量与钻孔统计"
description: "在导出前核对封装总数、面积和钻孔分组。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "电路板统计报告", "钻孔", "电路板面积", "封装计数"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 电路板统计报告"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#board-statistics"
  - title: "KiCad 9.0 · PCB 编辑器 · 钻孔文件"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#drill-files"
---

# 电路板尺寸、器件数量与钻孔统计

在 PCB 编辑器选择**检查 → 显示电路板统计报告**。常规页列出板宽、板高、面积和对象数量。

- **面积**根据板框计算。切换**不在电路板面积中包含孔**，比较扣除通孔前后的数值。

- **封装**按所在面与安装类型分组。排除无焊盘封装会改变总数。BOM 还可能省略 DNP 或设置为排除的符号。

![电路板范围、封装计数、孔型分组](./assets/controls.svg)

- **钻孔**按形状、X/Y 尺寸、金属化、焊盘或过孔类型和跨层分组。相同孔径可以分列多行。

- 用**生成报告文件**保存统计。对照同一版电路板的钻孔图核对镀孔、非镀孔和槽孔分组。
