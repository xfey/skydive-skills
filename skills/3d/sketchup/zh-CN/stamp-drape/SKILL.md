---
name: sketchup-stamp-drape
title: "印章平台与曲面投影边界"
description: "生成带过渡坡的平台，或沿投影边线切分地形表面。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["印章", "投影", "偏移", "地形", "三角网"]
sources:
  - title: "SketchUp · 在地形上放置模型和物体"
    url: "https://help.sketchup.com/zh-cn/sketchup/placing-models-and-objects-your-terrain"
  - title: "SketchUp · 雕刻和微调地形"
    url: "https://help.sketchup.com/zh-cn/sketchup/sculpting-and-fine-tuning-terrain"
  - title: "SketchUp · 创建 3D 地形"
    url: "https://help.sketchup.com/zh-cn/sketchup/creating-terrain-scratch"
---

# 印章平台与曲面投影边界

将源对象放在地形群组正上方。**工具 → 沙箱 → 印章**按底面轮廓改变高程，**投影**则将所选边线竖直投射到网格上。

- 使用印章前先退出群组和组件编辑。激活工具，单击源对象，在点选目标地形前输入**偏移**，如 `2m`。

- 上下移动设定平台高程，单击结束。同样的高差下偏移越大，过渡坡越缓。网格边界内须留出过渡空间。

![印章  ·  平台与边坡 · 投影  ·  贴合地形](./assets/controls.svg)

- 使用投影时预选网格上方的源边。启动**投影**并单击地形。原线保留，投影线段贴合各三角面。

- 进入地形群组，选择投影形成的闭合面域填充材质。轮廓断开或伸到网格以外时，曲面可能仍连为一体。

- 地形宜在每个平面位置只有一个高程。悬挑部分会让同一条垂直投影线产生多个交点。
