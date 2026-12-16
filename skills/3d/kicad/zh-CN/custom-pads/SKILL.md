---
name: kicad-custom-pads
title: "自定义焊盘图元与锚点定位"
description: "合并铜层图形构成单个焊盘，控制走线接入位置。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["封装编辑器", "自定义焊盘", "焊盘编辑模式", "锚点", "图形"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 自定义焊盘形状"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#custom-pad-shapes"
  - title: "KiCad 9.0 · PCB 编辑器 · 焊盘属性"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#footprint-pad-properties"
---

# 自定义焊盘图元与锚点定位

在封装编辑器把基础焊盘放到布线捕捉点。选中后按 **⌘E**（Windows/Linux 为 **Ctrl+E**）启用**以图形形状编辑焊盘**。

- **锚点**保留基础焊盘的编号、类型和孔。在组合形状中移动基础焊盘可改变布线目标。

- **重叠图元**应在编辑铜层形成连通区域。结束编辑后，未连接的图形仍为独立对象。

![基础焊盘、铜层图元、组合焊盘](./assets/controls.svg)

- 再次按相同快捷键**完成焊盘编辑**。其他焊盘仍独立存在，可用相同编号的重叠焊盘增加捕捉点。

- 线图元上的**热焊盘模板**指定引线位置。添加后取代自动定位，仍可另设引线宽度和间隙。
