---
name: kicad-length-tuning
title: "走线目标长度与蛇形线控制点"
description: "为点到点走线增加长度，调整蛇形线可用空间。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "长度调整", "蛇形线", "振幅", "间距"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 长度调整"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#length-tuning"
  - title: "KiCad 9.0 · PCB 编辑器 · 编辑调整规则"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#editing_tuning_patterns"
  - title: "KiCad 9.0 · PCB 编辑器 · 设置目标长度与偏差"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#setting_target_length_and_skew"
---

# 走线目标长度与蛇形线控制点

在**布线**菜单按 **7** 使用**调整单端走线长度**，按 **8** 使用**调整差分对走线长度**。悬停查看实际与目标长度。

- **单击**线段并沿线移动生成蛇形线。成对调长要求选择耦合段，分支会限制测量路径。

- **1 / 2** 增大或减小间距，**3 / 4** 增大或减小振幅。再次单击生成可编辑的调整图案。

![原始长度、增加长度、调整边界](./assets/controls.svg)

- 拖动**端部控制点**改变可用长度，角部控制点改变最大振幅。边界过小时，即使用满振幅也可能达不到目标。

- 按 **E** 编辑局部目标。未启用覆盖时，适用的 `length` 规则优先。修改规则后使用**编辑 → 更新所有调整规则**。
