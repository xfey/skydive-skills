---
name: sketchup-groups-components
title: "几何粘连、群组与共享定义"
description: "建立编辑边界，控制几何修改是否同步至副本。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["创建群组", "创建组件", "创建唯一", "炸开"]
sources:
  - title: "SketchUp · Grouping Geometry"
    url: "https://help.sketchup.com/zh-cn/sketchup/grouping-geometry"
  - title: "SketchUp · Creating a Basic Component"
    url: "https://help.sketchup.com/zh-cn/sketchup/creating-basic-component"
  - title: "SketchUp · Changing a Single Component Instance"
    url: "https://help.sketchup.com/zh-cn/sketchup/changing-single-component-instance"
---

# 几何粘连、群组与共享定义

**编辑 → 创建群组**隔离所选几何体。同一环境中的原始边和面会粘连。横穿面的新线可把面分开，移动共有边会同时拉伸两侧。

- 成组前可三击选中相连几何体。若已与其他部分相连，手动选择所需面与边界。复制出的群组可独立编辑。

- **编辑 → 制作组件**（`G`）创建带名称的定义。勾选**用组件替换选择项**，把当前选区变成首个实例。

![群组  ·  独立编辑 · 组件  ·  同步编辑](./assets/controls.svg)

- 双击组件进入内部编辑，所有关联实例同步更新。对关闭的实例移动、旋转或缩放，只改变该实例的位置、方向或大小。

- 进入实例之前右键**创建唯一**（Make Unique），生成独立定义。嵌套组件仍可能共享定义，子组件也要单独修改时需再次创建唯一。

- 单击外部退出。**炸开**把内容释放到父级，散边会重新粘连。**锁定**可防止误移关闭的对象。
