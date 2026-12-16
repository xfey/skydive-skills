---
name: kicad-library-updates
title: "比较与同步已放置的库项目"
description: "控制哪些库更新可以覆盖原理图符号和电路板封装的本地修改。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "与库符号同步", "从库中更新封装", "将封装与库比较"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 更新与替换符号"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#updating-and-exchanging-symbols"
  - title: "KiCad 9.0 · PCB 编辑器 · 更新与替换封装"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#updating-and-exchanging-footprints"
  - title: "KiCad 9.0 · PCB 编辑器 · 比较电路板与库中的封装"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#comparing-footprints"
---

# 比较与同步已放置的库项目

放置时会保存本地副本。在 PCB 编辑器中选中封装，用**检查 → 将封装与库比较**查看差异。

- **工具 → 从库中更新封装**读取当前库标识对应的内容。可将范围限定为所选封装或匹配位号。

- **重置选项**控制文本位置、属性与 3D 模型。需保留的电路板本地修改应从重置范围中排除。

![库副本、比较差异、电路板实例](./assets/controls.svg)

- 在原理图编辑器中，**工具 → 与库符号同步**也可选择要更新的字段。应用前核对自定义值。

- **更改**可切换到另一器件标识。引脚或焊盘几何形状变化后，检查连线端点并重新运行相应的 ERC 或 DRC。
