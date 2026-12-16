---
name: gimp-layer-groups
title: "图层组、通过模式与共用蒙版"
description: "控制子图层混合是否影响组外的下方图层。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["新建图层组", "通过", "组蒙版", "不透明度", "图层合成"]
sources:
  - title: "GIMP 3.0 — Layer Groups"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-layer-groups.html"
  - title: "GIMP 3.0 — Add Layer Masks"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-layer-mask-add.html"
---

# 图层组、通过模式与共用蒙版

组有独立的不透明度、模式和蒙版。组边界随所有子图层的范围变化。

`图层 > 新建图层组`

1. 给组命名，把图层拖到组上，折叠前检查缩进。
2. 用**正常**隔离合成。子图层先与组内内容混合。
3. 用**通过**让子图层模式与组下方的背景交互。可用设为相乘的子图层比较。

![子图层 · 组内合成 · 共用蒙版](./assets/diagram.svg)

4. 选中组，用`图层 > 蒙版 > 添加图层蒙版`设置共用边界。各层自己的蒙版仍然生效。
5. 移动子图层可能缩小组边界并裁掉部分组蒙版。整体移动组可保留对位关系。
