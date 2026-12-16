---
name: rhino-layer-hierarchy
title: "图层层级、物件属性与锁定"
description: "用子图层组织物件，区分父图层控制的状态和本层设置。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Layer", "NamedSelections", "图层", "子图层", "锁定"]
sources:
  - title: "McNeel · Rhino 8 · Layer"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/layer.htm"
  - title: "McNeel · Rhino 8 · NamedSelections"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/namedselections.htm"
---

# 图层层级、物件属性与锁定

**图层**面板 `_Layer` 分列管理绘制位置、显示状态和选取锁定。

- 选中一行后用**新子图层**建立下级行。取消物件选择后，在状态栏弹出图层列表中选择当前图层，已有物件仍在原图层。

- 要移动已选物件，右击目标图层并选**变更物件图层**。用**复制物件到图层**则保留原物件。

![图层层级、物件属性与锁定 · 父图层关闭 / 父图层打开](./assets/controls.svg)

- 半亮灯泡或半锁定图标表示状态由上级控制。先打开或解锁父图层，单独关闭的子图层会保持关闭。

- 按列指定颜色、材质、线型和打印宽度。物件属性采用**随图层**时才跟随相应列。跨层调用物件可用**已命名选集** `_NamedSelections`。
