---
name: kicad-measure-dimensions
title: "临时测量与永久尺寸标注"
description: "读取角度或距离，在文档层放置尺寸标注。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "测量工具", "对齐标注", "正交标注", "⌘⇧M (Ctrl+Shift+M)"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 测量工具"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#measurement-tool"
  - title: "KiCad 9.0 · PCB 编辑器 · 尺寸标注"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#dimensions"
  - title: "KiCad 9.0 · PCB 编辑器 · 尺寸标注格式选项"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#尺寸标注格式选项"
---

# 临时测量与永久尺寸标注

在 PCB 编辑器按 **⌘⇧M**（Windows/Linux 为 **Ctrl+Shift+M**）使用**检查 → 测量工具**。依次单击起点和终点。

- **ΔX 和 ΔY** 是沿轴投影，直线距离为 `√(ΔX² + ΔY²)`。两轴偏移 3 mm 和 4 mm 时直线距离为 5 mm。

- **角度**以水平线为基准。测节距捕捉焊盘中心，测板尺寸捕捉轮廓端点。退出工具后临时读数消失。

![轴向偏移、直线距离、尺寸线](./assets/controls.svg)

- **放置 → 绘制测量标注**创建永久对象。对齐标注沿测量方向，正交标注投影到单个轴。

- 按 **E** 设置单位、精度、箭头和文字位置。标注放在 `User.Drawings` 等绘图层，避免混入 `Edge.Cuts`。
