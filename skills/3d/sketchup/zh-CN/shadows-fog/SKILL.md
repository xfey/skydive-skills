---
name: sketchup-shadows-fog
title: "地理阴影、实体投影与雾效"
description: "设置日照时间，分别指定投射与接收阴影的实体，并设定雾效距离。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["阴影", "UTC", "投射阴影", "接收阴影", "雾效"]
sources:
  - title: "SketchUp · Casting Real-World Shadows"
    url: "https://help.sketchup.com/zh-cn/sketchup/casting-real-world-shadows"
  - title: "SketchUp · Inspecting an Entity"
    url: "https://help.sketchup.com/zh-cn/sketchup/inspecting-entity"
  - title: "SketchUp · Letting the Fog Roll into Your Model"
    url: "https://help.sketchup.com/zh-cn/sketchup/letting-fog-roll-your-model"
  - title: "SketchUp · I'm Unable to Set the North Angle for My Model"
    url: "https://help.sketchup.com/zh-cn/sketchup/im-unable-set-north-angle-my-model"
---

# 地理阴影、实体投影与雾效

**窗口 → 阴影**（Windows **窗口 → 默认面板 → 阴影**）开启**显示/隐藏阴影**。分析日照时先通过**文件 → 添加位置**设置场地坐标和正北偏移。

- 按选定日期的当地民用时间设置 **UTC** 时差，适用时计入夏令时。再设**日期**和**时间**。时差错一小时会使整套日照结果错位。

- **亮部**和**暗部**调整明暗平衡。**使用太阳着色**可在关闭投影时保留方向性明暗。**在面上**和**在地面上**控制全局接收范围。

![投射与接收 · 雾效  ·  起雾至不可见](./assets/controls.svg)

- 在**实体信息**展开可用选项。取消**投射阴影**可去掉该实体投向别处的影子。若有**接收阴影**，取消它可去掉落在该实体上的影子。

- 打开**雾效 → 显示雾效**。**距离**左控点表示开始起雾，右控点表示完全不可见。两点越近，过渡越陡。缩放后重新观察。

- 在**场景**中勾选**阴影设置**保存日照时间，勾选**样式和雾效**保存雾效。分场景记录不同时刻，保持同一机位便于比较。
