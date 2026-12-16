---
name: rhino-boolean-solids
title: "布尔区域、运算顺序与失败诊断"
description: "根据保留体积判断联集、差集、交集和布尔运算分割的结果。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["BooleanUnion", "BooleanIntersection", "BooleanDifference", "BooleanSplit", "Boolean2Objects", "Intersect", "Dir", "实体", "布尔运算"]
sources:
  - title: "McNeel · Rhino 8 · BooleanUnion"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/booleanunion.htm"
  - title: "McNeel · Rhino 8 · Intersect"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/intersect.htm"
  - title: "McNeel · Rhino 8 · Dir"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/dir.htm"
---

# 布尔区域、运算顺序与失败诊断

对相交的封闭实体 A 和 B，**实体**菜单提供四种处理公共体积的方式。

- **联集** `_BooleanUnion` 合并两者体积并去掉内部面。**交集** `_BooleanIntersection` 只保留公共部分。

- **差集** `_BooleanDifference` 先选 A，按 Enter，再选切割物件 B。交换顺序可得 B 减 A。**布尔运算分割** `_BooleanSplit` 将公共部分与余下部分分开。

![布尔区域、运算顺序与失败诊断 · 联集 / 差集 / 交集](./assets/controls.svg)

- 两个物件可用**布尔运算两个物件** `_Boolean2Objects`，连续单击切换结果，在所需区域按 Enter。

- 运算失败时先对输入做**交集** `_Intersect`，在应为封闭环的地方找断口或分支。开放面用**方向** `_Dir` 查看法线，方向决定保留侧。
