---
name: kicad-thermal-relief
title: "缓释热焊盘间隙、引线宽度与重写"
description: "决定同网络焊盘如何连接覆铜，定位花焊盘引线不足的原因。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "缓释热焊盘", "引线宽度", "花焊盘间隙", "焊盘连接"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 使用敷铜"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#working-with-zones"
  - title: "KiCad 9.0 · PCB 编辑器 · 连接选项卡"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#connections_tab"
  - title: "KiCad 9.0 · PCB 编辑器 · 约束"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#board-setup-constraints"
---

# 缓释热焊盘间隙、引线宽度与重写

选中填充区边界按 **E**，找到焊盘连接方式。修改后按 **B** 重新生成实际铜箔。

- **实心**使焊盘与覆铜融为一体。**缓释热焊盘 (花焊盘)** 留出间隙，用铜引线跨接。仅 PTH 选项将此方式限于镀通孔。

- **间隙**决定焊盘周围的隔离距离，**引线宽度**决定各铜桥宽度。邻近间距限制可能截短或移除引线。

![实心连接、四根引线、引线不足](./assets/controls.svg)

- 在**焊盘属性 → 连接**可覆盖封装与填充区设置。9.0 的间隙或宽度留空表示继承，8.0 用零表示继承。

- **DRC** 按电路板配置的下限检查实际连通的引线数。调整全板下限前先检查狭窄通道与焊盘局部设置。
