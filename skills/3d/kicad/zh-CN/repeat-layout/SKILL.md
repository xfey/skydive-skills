---
name: kicad-repeat-layout
title: "多通道布局与布线复刻"
description: "在 KiCad 9 将参考通道的布局布线映射到重复电路。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "多通道", "布置规则域", "复刻布局", "元件类"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 多通道布局"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#multichannel"
  - title: "KiCad 9.0 · PCB 编辑器 · 多通道设计的原理图设置"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#multichannel-schematic"
  - title: "KiCad 9.0 · PCB 编辑器 · 多通道设计的电路板设置"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#multichannel_design_procedure_board"
---

# 多通道布局与布线复刻

在 PCB 编辑器选择**工具 → 多通道 → 生成布置规则域**，用重复层次图纸或元件类标识通道。

- **布置**将规则域绑定到通道。各域分别命名并清除无意添加的禁布限制。两端都要启用待复制层。

- **参考规则域**包含已手动布局布线的通道。各目标通道的对应器件及局部连接应保持一致。

![参考通道、匹配器件、复刻布局](./assets/controls.svg)

- 用**工具 → 多通道 → 复刻布局**选择参考域及兼容目标域，指定复制布局、走线及其他对象的范围。

- **共有层**决定可复制的项目。放置后按 **B** 重填，检查边界连接。KiCad 8 没有此内置复刻命令。
