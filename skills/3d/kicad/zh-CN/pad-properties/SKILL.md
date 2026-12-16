---
name: kicad-pad-properties
title: "贴片、镀通孔与非镀通孔焊盘"
description: "匹配焊盘类型、铜层、钻孔形状和电气编号。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["封装编辑器", "焊盘属性", "贴片 SMD", "通孔 THT", "非电镀孔 NPTH"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 焊盘属性"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#footprint-pad-properties"
  - title: "KiCad 9.0 · PCB 编辑器 · 常规选项卡"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#general_tab"
  - title: "KiCad 9.0 · PCB 编辑器 · 连接选项卡"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#connections_tab"
---

# 贴片、镀通孔与非镀通孔焊盘

在封装编辑器用右侧工具栏放置焊盘，指向焊盘按 **E** 打开**焊盘属性**。先选类型，再设铜箔尺寸。

- **贴片 (SMD)** 通常使用单侧外层铜及对应阻焊和锡膏层。焊盘编号关联符号引脚，无钻孔。

- **通孔**焊盘带金属化孔。同心圆形焊盘的环宽为 `(焊盘直径 − 孔径) / 2`。椭圆孔需设置两个尺寸。

![贴片、金属化孔、机械孔](./assets/controls.svg)

- **非电镀孔 (NPTH), 机械**定义非金属化孔，无电气焊盘编号。孔或槽的尺寸与阻焊开窗分别设置。

- 9.0 的 **Padstack 模式**支持分别设置顶层、内层和底层铜形状，或逐层自定义。修改尺寸前确认当前编辑层。
