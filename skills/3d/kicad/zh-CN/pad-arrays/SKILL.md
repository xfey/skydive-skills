---
name: kicad-pad-arrays
title: "封装阵列、间距与焊盘编号"
description: "生成规则焊盘阵列，设置连续编号或坐标编号。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["封装编辑器", "创建阵列", "焊盘编号", "栅格阵列", "圆形阵列"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 编辑多个焊盘"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#working_with_multiple_pads"
  - title: "KiCad 9.0 · PCB 编辑器 · 阵列"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#creating-arrays"
  - title: "KiCad 9.0 · PCB 编辑器 · 封装向导"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#footprint-wizards"
---

# 封装阵列、间距与焊盘编号

在封装编辑器选中焊盘，右键选择**从选区创建 → 创建阵列**，快捷键 **⌘T**（Windows/Linux 为 **Ctrl+T**）。

- **栅格阵列**分别设置两轴数量和中心距。N 个中心、节距 p 对应的总跨度为 `(N − 1) × p`。

- **编号**可从首个未用编号或指定值开始。行列布局可用坐标编号，需确认遍历方向。

![中心距、行列阵列、圆周间隔](./assets/controls.svg)

- **圆形阵列**由圆心和角度步长定义。整圈等分为 N 个位置时步长为 `360° / N`。

- 工具栏的**封装向导**可生成完整参数化图案。将预览结果传入编辑器，再调整外框并保存到库。
