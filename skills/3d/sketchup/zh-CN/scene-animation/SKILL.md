---
name: sketchup-scene-animation
title: "场景过渡、停留与动画导出"
description: "编排视图顺序，分开控制移动与停留时间，设置导出画幅和线宽。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["动画", "场景过渡", "场景延迟", "MP4"]
sources:
  - title: "SketchUp · Animating Scenes"
    url: "https://help.sketchup.com/zh-cn/sketchup/animating-scenes"
  - title: "SketchUp · 创建场景"
    url: "https://help.sketchup.com/zh-cn/sketchup/creating-scenes"
  - title: "SketchUp · 查看模型"
    url: "https://help.sketchup.com/zh-cn/sketchup/viewing-model"
---

# 场景过渡、停留与动画导出

在**场景 → 显示详情**勾选**包含在动画中**。用上移或下移场景调整顺序。未勾选的场景仍可手动调用。

- 各关键视图都保存**相机位置**。添加中间场景可引导路径绕开几何体。标记变化只切换可见性，无法在对象位置间插值。

- **视图 → 动画 → 设置**打开**模型信息 → 动画**。启用**场景过渡**并以秒设定移动时间。关闭过渡可直接切换。

![过渡  ·  24 帧/秒，2 秒 · 停留  ·  24 帧/秒，0.5 秒](./assets/controls.svg)

- **场景延迟**控制到达后的停留。24 帧/秒下，2 秒过渡占 48 帧，0.5 秒停留增加 12 帧静止画面。连续移动设为零延迟。

- 选起始场景 → **视图 → 动画 → 播放**。输出用**文件 → 导出 → 动画**，选择 MP4 等视频格式或图像序列。

- 在**选项**设帧率与分辨率。**预览帧大小**可查看宽高比裁切。若输出分辨率下边线太细，增大**线条比例乘数**。
