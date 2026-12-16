---
name: sketchup-paint-bucket
title: "颜料桶取样与替换范围"
description: "按相连面、单个对象或整个模型替换相同材质。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["颜料桶", "取样", "所有相连项", "所有匹配项"]
sources:
  - title: "SketchUp · Applying Materials"
    url: "https://help.sketchup.com/zh-cn/sketchup/applying-materials"
  - title: "SketchUp · Replacing a Material"
    url: "https://help.sketchup.com/zh-cn/sketchup/replacing-material"
  - title: "SketchUp · Calculating Material Area"
    url: "https://help.sketchup.com/zh-cn/sketchup/calculating-material-area"
---

# 颜料桶取样与替换范围

**工具 → 颜料桶**（`B`）打开材质面板。选择色块并单击面，也可预选多个面一次填充。

- 配合 **⌘**（Windows **Alt**）从已有面取样。恢复填充后单击目标面。从贴图面取样还能取得其映射方式。

- **⌥**（Windows **Ctrl**）启用**所有相连项**。单击面后，相连区域中使用相同材质的面一起替换。分离区域保留原材质。

![所有相连的同材质面 · 所有匹配的面](./assets/controls.svg)

- **Shift** 启用**所有匹配项**，替换模型中相同材质。**⇧⌥**（Windows **Shift+Ctrl**）限制在同一对象内，包含其中互不相连的区域。

- 给关闭的群组或组件上色，会影响内部仍使用**默认**材质的面。面上直接指定的材质优先。进入对象并给面填充默认材质即可恢复继承。

- 统计用量时，右键直接填色的面 → **面积 → 材质**，汇总使用该材质的面。**实体信息**则显示选中面的面积。
