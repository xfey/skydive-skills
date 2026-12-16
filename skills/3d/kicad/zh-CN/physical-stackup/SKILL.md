---
name: kicad-physical-stackup
title: "物理叠层与布线层对"
description: "设置铜层顺序和介电层厚度，再选择布线切换的层对。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "电路板配置", "物理叠层", "介电层", "设置层对"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 配置电路板层叠和物理参数"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#board-setup-stackup"
  - title: "KiCad 9.0 · PCB 编辑器 · 板层"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#板层"
  - title: "KiCad 9.0 · PCB 编辑器 · 层对"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#layer_pairs"
---

# 物理叠层与布线层对

在 PCB 编辑器打开**文件 → 电路板配置 → 电路板叠层 → 物理叠层**。布线前设置偶数铜层。

- **F.Cu** 与 **B.Cu** 之间为内铜层。在**板层编辑器**中启用技术层并自定义名称。

- **介电层**隔开铜层。填写材料、厚度和相对介电常数。锁定固定厚度，再调整未锁定介电层以满足总板厚。

![铜层顺序、芯层厚度、布线层对](./assets/controls.svg)

- **板厚**影响三维导出和过孔长度计算。布线层对只指定目标层，保持物理叠层不变。

- 用**布线 → 设置层对**或工具栏双色块选择层对。9.0 按 **Shift+V** 循环预设层对。布线时按 **V** 放置过孔并切换到层对的另一层。
