---
name: kicad-mask-paste
title: "阻焊扩展与锡膏钢网开口"
description: "计算开窗尺寸，区分继承间距与显式零值。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["封装编辑器", "阻焊", "锡膏", "间距重写", "钢网"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 间距重写选项卡"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#clearance_overrides_tab"
  - title: "KiCad 9.0 · PCB 编辑器 · 间距重写和设置"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#clearance_overrides_and_settings"
  - title: "KiCad 9.0 · PCB 编辑器 · 配置电路板层叠和物理参数"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#board-setup-stackup"
---

# 阻焊扩展与锡膏钢网开口

在封装焊盘上按 **E** 打开**间距重写**。对照**电路板配置 → 阻焊/锡膏**中的设置。

- **阻焊扩展**对每条边生效。1.00 mm 焊盘向外扩展 0.05 mm 后，合并相邻开窗前的开口为 1.10 mm。

- **锡膏**开口叠加绝对和相对调整量。负值缩小钢网开口，矩形焊盘应分别核对两个方向。

![铜焊盘、扩大阻焊开窗、缩小锡膏开口](./assets/controls.svg)

- **所在层**决定是否生成开口。未勾选 `F.Paste` 的焊盘自身不会生成顶层锡膏开口。

- 对其他网络的**焊盘间距**单独控制。9.0 留空表示继承，填零表示明确设为零。8.0 填零表示继承上级间距。
