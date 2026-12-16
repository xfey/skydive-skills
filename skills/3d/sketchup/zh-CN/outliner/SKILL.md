---
name: sketchup-outliner
title: "大纲层级与编辑可见性"
description: "调整嵌套对象归属，临时隔离正在编辑的组件而不改动显隐状态。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["大纲", "层级", "隐藏模型的其余部分", "隐藏相似组件"]
sources:
  - title: "SketchUp · Hierarchies in the Outliner"
    url: "https://help.sketchup.com/zh-cn/sketchup/working-hierarchies-outliner"
  - title: "SketchUp · Grouping Geometry"
    url: "https://help.sketchup.com/zh-cn/sketchup/grouping-geometry"
  - title: "SketchUp · Editing All Instances of a Component"
    url: "https://help.sketchup.com/zh-cn/sketchup/editing-all-instances-component"
---

# 大纲层级与编辑可见性

**窗口 → 大纲**（Windows **窗口 → 默认面板 → 大纲**）列出群组、组件和剖面。展开箭头查看子项。

- 单击一行可在模型中选中它。在**实体信息**中为同一定义的不同实例分别命名。用筛选框缩小长列表范围。

- 将一行拖至新父项，待目标高亮后松开。拖到上级节点可移出当前层级。新缩进表示对象所在的编辑环境。

![调整前  ·  属于 A · 调整后  ·  属于 B](./assets/controls.svg)

- 在共享定义内调整归属会同步影响父组件的其他实例。只改一个分支时，先对父组件**创建唯一**。

- 眼睛图标隐藏整个分支。父项或标记不可见时，即便打开子项眼睛仍可能看不见。双击群组或组件进入编辑。

- 编辑时用**视图 → 组件编辑 → 隐藏模型的其余部分**隔离周边对象，**隐藏相似组件**则隐藏同一定义的其他实例。两项仅在编辑期间生效。
