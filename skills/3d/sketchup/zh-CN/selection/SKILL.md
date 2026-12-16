---
name: sketchup-selection
title: "框选方向、连击与关联选择"
description: "按连接关系、材质或标记扩选，并剔除多余的实体类型。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["选择", "套索", "边界线", "相同标记"]
sources:
  - title: "SketchUp · 选择几何体"
    url: "https://help.sketchup.com/zh-cn/sketchup/selecting-geometry"
  - title: "SketchUp · Entity Context Menus"
    url: "https://help.sketchup.com/zh-cn/context-menu-items-entities"
---

# 框选方向、连击与关联选择

**工具 → 选择**（**空格**）单击选一个实体。双击散面可连同边界一起选中，双击边会带上相邻面。三击选中相连的全部原始几何体。

- 双击群组或组件会进入编辑状态。内部选择止于编辑边界，单击关闭的群组或组件则选中整体。

- 从空白处**左向右**拖动只选完全包围的对象，**右向左**拖动连相交的也选中。**Shift+空格**启动套索选择，可徒手勾边。

![左向右  ·  完全包含 · 右向左  ·  相交或包含](./assets/controls.svg)

- 按住 **⌥**（Windows **Ctrl**）加选，**Shift** 切换选中状态，**⇧⌥**（Windows **Shift+Ctrl**）减选。框选时也适用。

- 右键**选择**子菜单中，对面选**边界线**，对边选**相连面**。**所有相连项**沿几何连接扩选。混选时用**取消选择边线**仅保留面。

- **所有相同材质**与**所有相同标记**按属性匹配，也能选中互不相连的实体。菜单项随右键对象变化。
