---
name: after-effects-mask-write-on
title: "描边效果：蒙版顺序与原图显现"
description: "按蒙版顺序控制描边，切换笔刷直接绘制与按原图 Alpha 显现。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["描边", "蒙版顺序", "显示原始图像", "蒙版路径"]
sources:
  - title: "在 After Effects 中生成效果"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/generate-effects.html"
  - title: "管理形状路径和蒙版并对其进行动画制作"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/animate-shape-paths-and-masks/animating-shape-paths-masks.html"
  - title: "星美男 AE 公开课 • 96 手写文字"
    url: "https://www.lookae.com/xmn-ae/"
---

# 描边效果：蒙版顺序与原图显现

描边效果沿一条或多条蒙版路径绘制。**绘画样式** 决定将线条叠在原图上、绘制到透明背景，还是显现原有像素。

1. 选中图层，用 **钢笔工具（G）** 绘制蒙版。第一个顶点和路径方向决定描边的起点与行进方向。不相连的线段用独立的开放蒙版。

2. 按 **M**，按播放顺序排列蒙版，模式设为 **无**。添加 `效果 > 生成 > 描边`。在 **路径** 选单条蒙版，或启用 **所有蒙版**。

![描边 • 显示原始图像、结束 0%、结束 50%、结束 100%](./assets/diagram.svg)

3. 开启 **依次描边** 可顺序绘制，关闭则并行绘制。用 **在原始图像上** 查看覆盖范围。**画笔大小** 控制宽度，**画笔硬度** 控制边缘虚实。

4. 选 **绘画样式 > 显示原始图像** 沿路径显现原图，选 **在透明背景上** 则只输出线条。把 **结束** 从 **0%** 变到 **100%** 可延长绘制区间。

5. 错开 **开始** 和 **结束** 的关键帧可得到沿路径移动的线段。弯曲处出现点状断口时减小 **间距**。不同宽度或时序的路径可分别使用独立描边效果。
