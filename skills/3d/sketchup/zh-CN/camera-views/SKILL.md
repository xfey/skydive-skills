---
name: sketchup-camera-views
title: "投影方式、标准视图与视野"
description: "选择可按比例出图的正投影视图，或用焦距和角度设置透视。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["平行投影", "透视投影", "视野", "缩放"]
sources:
  - title: "SketchUp · 查看模型"
    url: "https://help.sketchup.com/zh-cn/sketchup/viewing-model"
  - title: "SketchUp · 默认键盘快捷键"
    url: "https://help.sketchup.com/zh-cn/default-keyboard-shortcuts"
---

# 投影方式、标准视图与视野

**相机 → 标准视图**设置观察方向。将**顶视图**或**前视图**与**相机 → 平行投影**组合，得到可按比例输出的平面图或立面图。

- 平行线保持平行。只有平行于画面的长度按真实比例投影，**等轴测**中倾斜的边仍会缩短。

- **透视投影**使远处物体变小。**两点透视**保持竖线直立，切换后用平移构图。环绕观察会回到普通透视。

![平行投影 · 透视投影  ·  近大远小](./assets/controls.svg)

- 透视模式选**相机 → 视野**或**缩放**（`Z`）。输入 `60deg` 指定角度，或 `35mm` 指定焦距。角度越大或焦距越短，视野越宽。

- 缩放工具激活时按住 **Shift** 拖动可改变视角。滚动滚轮则朝光标位置靠近或远离。**Shift+Z** 显示整个模型。
