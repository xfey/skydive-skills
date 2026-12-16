---
name: blender-view-layer-holdout
title: "视图层的集合排除、阻隔与间接可见性"
description: "按视图层设置集合可见性，区分完全排除、透明挖空与仅间接贡献。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["视图层", "阻隔", "仅间接", "集合"]
sources:
  - title: "Blender 4.5 · 简介"
    url: "https://docs.blender.org/manual/zh-hans/4.5/scene_layout/view_layers/introduction.html"
  - title: "Blender 4.5 · 界面"
    url: "https://docs.blender.org/manual/zh-hans/4.5/editors/outliner/interface.html"
  - title: "Blender 4.5 · 胶片"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/cycles/render_settings/film.html"
  - title: "Blender 4.5 · 渲染层节点"
    url: "https://docs.blender.org/manual/zh-hans/4.5/compositing/types/input/scene/render_layers.html"
---

# 视图层的集合排除、阻隔与间接可见性

集合组织物体，每个视图层可对同一集合层级设置独立可见性。

- 用 **M → 新建集合** 整理选中物体。在顶栏 **视图层** 旁新建另一层，选择 **复制设置**。

- 大纲视图切到 **视图层**，打开过滤弹窗显示限制列。取消集合勾选会从当前层排除该分支，同时属于其他可见集合的物体仍可能出现。

- 需要遮挡轮廓时保留集合勾选，打开 **阻隔** 和 **渲染属性 → 胶片 → 透明**。遮挡区域会在后方图像上挖出透明轮廓。

![集合对后方表面的影响](./assets/controls.svg)

- Cycles 选 **仅间接** 可隐藏摄像机直接可见的表面，保留阴影和反射。大纲视图的眼睛只控制视图显示。

- 按 **F12** 渲染。合成器按 **Shift+A** 为每层添加 **渲染层** 节点，分别指定视图层。将前景、背景接入 **Alpha上叠**。
