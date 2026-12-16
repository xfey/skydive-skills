---
name: powerpoint-align-distribute
title: "对齐基准与等距分布"
description: "选择对齐和分布的基准，控制宽度不一的对象在哪些边缘保持固定。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [对齐, 横向分布, 对齐幻灯片, 组合]
sources:
  - title: "对齐或排列对象 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/office/graphics-visuals/align-or-arrange-objects"
  - title: "Align and Distribute Pictures in PowerPoint 2016 for Windows | Indezine"
    url: "https://www.indezine.com/products/powerpoint/learn/picturesandvisuals/2016/align-distribute-pictures.html"
  - title: "使用键盘快捷方式创建 PowerPoint 演示文稿 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/powerpoint/use-keyboard-shortcuts-to-create-powerpoint-presentations"
---

# 对齐基准与等距分布

按住 Shift 依次单击对象。打开`形状格式 > 对齐`或`开始 > 排列 > 对齐`，选**对齐所选对象**，以选区外框为基准。

1. **左右居中**让对象共用垂直轴，**上下居中**共用水平轴。两项都应用会让对象中心重合。

2. 在选区内做**横向分布**至少选三个对象。最外侧两个保持不动。间隙 =（外框宽度 − 各对象宽度之和）÷（数量 − 1）。

![左右居中 (共用垂直轴)，上下居中 (共用水平轴)，横向分布 (等间隙)](./assets/align-distribute.svg)

3. 改选**对齐幻灯片**后以页面为基准，此时分布会计入两端空隙。对象总宽过大仍会重叠。

4. 要保留内部间距并整体居中，按 ⌘⌥G（Windows 为 Ctrl+G）组合，再对组合执行**对齐幻灯片 > 左右居中**。
