---
name: blender-geometry-nodes-capture-attribute
title: "捕捉属性的域与场求值顺序"
description: "在形变前保存场值，区分匿名属性与按名称访问的数据。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["几何节点", "捕捉属性", "存储已命名属性", "场"]
sources:
  - title: "Blender 4.5 · 捕捉属性"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/attribute/capture_attribute.html"
  - title: "Blender 4.5 · 存储已命名属性"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/attribute/store_named_attribute.html"
  - title: "Blender 4.5 · 设置位置"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/geometry/write/set_position.html"
---

# 捕捉属性的域与场求值顺序

场在使用它的节点处求值。仅把位置节点摆到左边无法冻结坐标。

- 点 **几何节点 → 新建**，用 **Shift+A** 把 **捕捉属性** 插入 **设置位置** 之前的几何连线，域选 **点**。

- 把 **位置** 拖到空白捕捉插口，创建矢量项。输出几何数据经过设置位置，再传给下游节点。

- 形变后用 **矢量运算 → 相减**，从当前 **位置** 减去捕捉值，得到位移。未经过捕捉节点的另一条几何分支没有这份数据。

![点域上的位移](./assets/controls.svg)

- 每个多边形取一个值选 **面**，UV 接缝等不连续数据选 **面拐**。转到点域时不同面拐值可能被平均。

- 跨修改器或供着色器读取时，在输出几何上用 **存储已命名属性**。同一节点树内让匿名属性插口连接到最后一个使用者。
