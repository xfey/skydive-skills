---
name: kicad-via-calculator
title: "过孔孔壁电阻与寄生参数"
description: "根据成品孔径、镀层和跨层长度估算电气与热参数。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["计算工具", "过孔外径", "镀层", "电阻", "电感"]
sources:
  - title: "KiCad 9.0 · 计算工具 · 过孔外径"
    url: "https://docs.kicad.org/9.0/zh/pcb_calculator/pcb_calculator.html#via-size"
  - title: "KiCad 9.0 · PCB 编辑器 · 编辑走线与过孔属性"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#track-and-via-properties"
---

# 过孔孔壁电阻与寄生参数

打开**计算工具 → 过孔外径**。根据示意图区分成品孔径 D 与镀层厚度 T。

- **过孔长度**是建模的孔壁长度。依据物理叠层填写跨层距离，并按显示单位输入镀层电阻率。

- **焊盘外径与隔离孔直径**分别描述焊环外缘和周围平面开口。开口应包含焊盘与两侧间距。

![成品孔、金属化孔壁、平面开口](./assets/controls.svg)

- **施加电流**决定压降与功耗。比较目标温升下的估算载流能力和预期电流。

- 用**相对介电常数**、阻抗和脉冲上升时间估算信号特性。保持几何尺寸不变，比较电容、电感和上升时间劣化。
