---
name: capcut-moving-mosaic
title: "局部马赛克、模糊与蒙版跟随"
description: "将马赛克或模糊限制在复合片段内，按目标位移和大小调整蒙版关键帧。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [局部马赛克, 模糊, 蒙版关键帧, 圆形, 反转]
sources:
  - title: "How to Blur a Moving Face in CapCut PC (Easy Tutorial) · Internet Things"
    url: "https://www.youtube.com/watch?v=SoNhzFWo8ro"
  - title: "电脑版剪映运动跟踪遮挡功能如何使用？分享手动跟自动两个方法。 · 国强极客"
    url: "https://www.youtube.com/watch?v=WWoJMBQpO5c"
  - title: "How To MOTION TRACK a MASK In CapCut PC · CapCut Made Simple"
    url: "https://www.youtube.com/watch?v=b6wbmA3aP3Y"
---

# 局部马赛克、模糊与蒙版跟随

上层提供打码画面，底层保留清晰原片。只移动蒙版，两层画面始终对齐。

1. 向上复制一层视频，对齐首帧，副本静音。将 `特效 > 画面特效 > 马赛克` 或 **模糊** 拖到副本上。若生成特效条，裁到与副本等长。

2. 只选副本和特效，右键 **新建复合片段**，打开 `画面 > 蒙版`。圆弧轮廓选 **圆形**，直边区域选 **矩形**。

![蒙版的位置和大小随目标变化](./assets/comparison.svg)

3. 区间起点点蒙版菱形，框住目标并留出余量。转向或大小变化时调整蒙版位置和尺寸。羽化带应留在需完全遮盖的区域之外。

4. 在移动最快处按 **← / →** 逐帧查看，边缘露出就补点。只有想保留主体清晰、模糊周围时才点 **反转**。

![局部打码，背景保持清晰](./assets/before-after.png)
