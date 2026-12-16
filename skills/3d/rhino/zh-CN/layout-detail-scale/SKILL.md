---
name: rhino-layout-detail-scale
title: "图纸配置子视图比例、锁定与图层覆盖"
description: "设置纸上尺寸与模型尺寸的对应关系，逐个子视图控制图层显示。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Layout", "Detail", "Layer", "子视图", "缩放比", "锁定", "打印线宽"]
sources:
  - title: "McNeel · Rhino 8 · Layout"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/layout.htm"
  - title: "McNeel · Rhino 8 · Detail"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/detail.htm"
  - title: "McNeel · Rhino 8 · Layer"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/layer.htm"
---

# 图纸配置子视图比例、锁定与图层覆盖

用**视图 → 图纸配置 → 新增图纸配置** `_Layout` 指定纸张、方向和起始子视图数。用**添加子视图** `_Detail` 补充视框。

- 双击内部启用子视图并设为平行视图。双击外部返回纸面，选边框打开**子视图属性**。

- 在**缩放比**中设 1 毫米纸上尺寸对应 50 毫米模型尺寸，即 1∶50。模型长 2 米时纸上为 40 毫米。模型以米计时注意单位选择。

![图纸配置子视图比例、锁定与图层覆盖 · 1∶50 / 1∶25 / 子视图开启](./assets/controls.svg)

- 居中后勾选**锁定**，防止平移或缩放改变视图。调整边框可改变裁切范围，重新取景先解除锁定。

- 启用目标子视图，打开**图层** `_Layer`。保持全局开启，按需覆盖**子视图开启、子视图颜色、子视图打印颜色、子视图打印线宽**。**新子视图开启**决定以后视框的默认值。
