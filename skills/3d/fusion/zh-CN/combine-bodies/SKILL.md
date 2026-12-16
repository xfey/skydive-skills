---
name: fusion-combine-bodies
title: "合并的目标实体、工具实体与保留工具"
description: "指定布尔运算的结果，并单独保留可复用的工具实体。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["合并", "保留工具", "求交"]
sources:
  - title: "Autodesk Fusion · 合并实体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-COMBINE.htm"
  - title: "Autodesk Fusion · 合并参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-REF-COMBINE.htm"
---

# 合并的目标实体、工具实体与保留工具

两个现有实体之间的布尔运算使用**设计 → 实体 → 修改 → 合并**。

- 选一个**目标实体**接收结果，再选一个或多个**刀具实体**提供运算体积。求差时互换两组选择会改变保留部分。

- **求并**合并相接或重叠的实体。只有点接触或线接触可能产生非流形结果，需要公共面或重叠体积。

![目标 A 与工具 B 的布尔运算](./assets/controls.svg)

- **求差**从目标减去工具覆盖的体积，**求交**仅保留重叠材料。只有面接触时交集没有体积。

- 启用**保留工具**可在其他操作中复用原工具。保留的工具仍占据切口时，在浏览器中将其隐藏即可看见结果。
