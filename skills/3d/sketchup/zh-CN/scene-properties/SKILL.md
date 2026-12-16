---
name: sketchup-scene-properties
title: "场景属性与选择性更新"
description: "恢复准确机位，或只切换可见性而不打乱当前视角。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["场景", "要保存的属性", "更新场景", "可见标记"]
sources:
  - title: "SketchUp · 创建场景"
    url: "https://help.sketchup.com/zh-cn/sketchup/creating-scenes"
  - title: "SketchUp · Creating and Editing a Style"
    url: "https://help.sketchup.com/zh-cn/sketchup/creating-and-editing-style"
  - title: "SketchUp · Animating Scenes"
    url: "https://help.sketchup.com/zh-cn/sketchup/animating-scenes"
---

# 场景属性与选择性更新

**窗口 → 场景**（Windows **窗口 → 默认面板 → 场景**）点**添加场景**保存当前视图。展开**显示详情**，命名并勾选**要保存的属性**。

- **相机位置**包括方向、缩放与视野。仅切换可见性时取消该项，调用场景会保留当前机位。

- **可见标记**记录标记开关。**隐藏的几何图形**和**隐藏对象**记录单独隐藏的状态。任一途径均可使对象不可见。

![保存相机  ·  固定机位 · 仅可见标记  ·  保持机位](./assets/controls.svg)

- **活动剖面**记住各级剖切，**坐标轴位置**保存绘图基准。**样式和雾效、阴影设置、环境设置**分别保存对应显示状态。

- 修改时先激活场景，调整视图，再点**更新场景**。在更新对话框仅勾选本次要刷新的属性，如可见标记，即可保留原有机位。

- 详情里的勾选项决定日后调用哪些属性，更新对话框控制本次写入。**更新场景缩略图**只刷新预览。几何修改会反映在所有场景中。
