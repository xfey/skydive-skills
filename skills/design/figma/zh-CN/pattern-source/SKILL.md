---
name: figma-pattern-source
title: "图案填充与共享源图层"
description: "让多个填充或描边引用同一图案源，各层独立控制平铺与缩放。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [图案填充, 平铺, 图案源, Figma Draw]
sources:
  - title: "Use patterns as a fill or stroke"
    url: "https://help.figma.com/hc/en-us/articles/31616030150167-Use-patterns-as-a-fill-or-stroke"
  - title: "Create a strawberry illustration using pattern fills, vector networks, and effects"
    url: "https://help.figma.com/hc/en-us/articles/33025308147223-Create-a-strawberry-illustration-using-pattern-fills-vector-networks-and-effects"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 图案填充与共享源图层

图案源可以是同一文件中的图层、组或画框。编辑源对象会更新引用它的图案。

- 多层图案源可按 **Cmd+G**（Windows **Ctrl+G**）成组。源对象与目标对象分开保留。用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Rename selection** 命名图案源，方便从图层面板查找。

- 点目标层的 **Fill** 或 **Stroke** 色块。选 **Pattern → Select source**，在画布上点源对象。

- **Tile type** 决定排列方式。支持方向的类型可设 **Direction**，用 **Alignment** 控制平铺对齐位置。

![同一图案源生成两种不同密度的平铺](./assets/pattern-source.svg)

- **Scale** 控制单元大小。**X spacing** 与 **Y spacing** 分别调节横纵间距，可单轴调整。

- 按 **Cmd+D**（Windows **Ctrl+D**）复制目标层。调整副本缩放或不透明度只影响本层，修改图案源则更新所有引用。
