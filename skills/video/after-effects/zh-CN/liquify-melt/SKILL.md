---
name: after-effects-liquify-melt
title: "液化：冻结区域、网格工具与扭曲强度"
description: "用蒙版保护局部像素，修改扭曲网格，用扭曲百分比控制变形动画。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["液化", "冻结区域蒙版", "变形", "扭曲百分比"]
sources:
  - title: "在 After Effects 中应用扭曲效果"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/distort-effects.html"
  - title: "星美男 AE 公开课 • 87 液体文字滴落"
    url: "https://www.lookae.com/xmn-ae/"
---

# 液化：冻结区域、网格工具与扭曲强度

网格记录形变，**扭曲百分比** 控制形变作用于图像的程度。同一张网格可以渐入和渐出。

1. 在目标层围绕要保护的区域画闭合蒙版。按 **M** 将蒙版模式设为 **无**，保留完整画面。

2. 加 `效果 > 扭曲 > 液化`，在 **冻结区域蒙版** 选择刚画的蒙版。设 **蒙版不透明度 100%**，羽化 **3–5 像素**。

![液化、冻结中心、拖动笔刷、扭曲 100%](./assets/diagram.svg)

3. 在 **效果控件** 中打开 **视图选项 > 视图网格**。选 **变形** 沿拖动方向推移像素。按细节宽度调 **笔刷大小**，降低 **笔刷压力** 以便逐步变形。

4. 网格折回的地方用 **重建** 工具局部恢复。关闭网格显示，扭曲网格本身不打关键帧。

5. 给 **扭曲百分比** 打关键帧。**0%** 显示原图，**100%** 应用完整网格变形。反向设置可逐渐复原。选关键帧按 **F9** 添加缓动。
