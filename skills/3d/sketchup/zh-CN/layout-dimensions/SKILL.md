---
name: sketchup-layout-dimensions
title: "LayOut 尺寸捕捉与模型标签"
description: "区分模型尺寸与纸面距离，模型修改后重新关联标注。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["LayOut", "线性尺寸", "自动比例", "重新连接到模型"]
sources:
  - title: "LayOut · Marking Dimensions"
    url: "https://help.sketchup.com/zh-cn/layout/marking-dimensions"
  - title: "LayOut · Labeling Items in Your Document"
    url: "https://help.sketchup.com/zh-cn/layout/labeling-items-your-document"
  - title: "LayOut · Perspective and Scale"
    url: "https://help.sketchup.com/zh-cn/layout/perspective-and-scale"
  - title: "SketchUp · 速查卡"
    url: "https://help.sketchup.com/zh-cn/quick-reference-cards"
---

# LayOut 尺寸捕捉与模型标签

启用**排列 → 对象捕捉**，选**工具 → 尺寸 → 线性**（`D`）。在同一比例视口内捕捉两个真实几何端点，再向外移动并单击放置尺寸线。

- 1:50 时纸上 100 mm 可代表 5 m。两端均捕捉到模型可显示模型尺寸。捕捉视口框或混用模型点与页面点，可能得到纸面距离。

- 在**尺寸样式**中为模型几何体保留**自动比例**。只有需指定已知比例时才关闭。单位与精度独立于视口比例设置。

![模型空间  ·  5 m · 图纸空间  ·  100 mm](./assets/controls.svg)

- 用**工具 → 尺寸 → 角度**标记两个方向。把标注圆弧放进所需角区。拖开拥挤的尺寸文字时保留原模型捕捉点。

- 模型修改后检查红色尺寸警告。参考点仍在时右键**重新连接到模型**。若顶点已删，把尺寸界线端点移到仍存在的推导点。

- 说明性信息可用**标签**引线连接模型。蓝色自动文本菜单可选场景名、组件属性或实体体积。可用字段取决于引线所指对象。
