---
name: kicad-teardrops
title: "泪滴尺寸与连接筛选"
description: "控制焊盘、过孔与变线宽处的渐变铜箔。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "泪滴", "曲化泪滴", "焊盘连接", "走线宽度"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 批量添加泪滴"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#adding_teardrops_in_bulk"
  - title: "KiCad 9.0 · PCB 编辑器 · 为单个对象添加泪滴"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#adding_teardrops_to_individual_objects"
  - title: "KiCad 9.0 · PCB 编辑器 · 泪滴的其他细节"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#other_details_about_teardrops"
---

# 泪滴尺寸与连接筛选

在 PCB 编辑器打开**编辑 → 添加泪滴**。选择通孔焊盘、贴片焊盘、过孔或走线连接，限定筛选范围后再添加或移除。

- **理想长度与宽度**按连接对象较小尺寸的百分比计算，并受绝对上限约束。线宽阈值可跳过已经较宽的连接。

- **曲化泪滴**使过渡边缘呈曲线。允许跨越两条走线可在首段过短时向第二段延伸。

![直接连接、直边泪滴、曲边泪滴](./assets/controls.svg)

- 优先使用**填充区连接**时，已连接覆铜的焊盘可能不会生成泪滴。可在**焊盘属性 → 连接**单独调整。

- 按 **B** 可随填充区一起重填泪滴。邻近铜箔可能截短过渡区域，应在填充后检查狭窄间隙。
