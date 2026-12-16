---
name: premiere-pro-lumetri-hue-curves
title: "Lumetri 色相饱和度曲线：取样与范围控制"
description: "按色相、亮度或饱和度选定范围，用三个取样点调整输出。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "26.x"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["Lumetri 颜色", "色相与色相", "色相与饱和度", "亮度与饱和度", "饱和度与饱和度"]
sources:
  - title: "在 Premiere 中使用色相和饱和度曲线"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/add-color-effects/correct-color-using-hue-and-saturation-curves.html"
---

# Lumetri 色相饱和度曲线：取样与范围控制

曲线名称前半部分指定选择依据，后半部分指定调整属性。

1. 打开**窗口 > Lumetri 颜色 > 曲线 > 色相饱和度曲线**。按颜色调整浓度用**色相与饱和度**，换色用**色相与色相**，调明暗用**色相与亮度**。

2. 用对应吸管在**节目监视器**取样，默认平均 5 × 5 像素。按住 **Cmd**（Windows **Ctrl**）取样扩大到 10 × 10。

3. 上下拖中心点改变输出。拖动时按住 **Shift** 锁定输入坐标。向外拉开两侧点可扩大影响范围。

![三点选区与过渡范围](./assets/controls.svg)

4. **亮度与饱和度**可单独降低暗部饱和度。**饱和度与饱和度**可压低高饱和像素，保留低饱和颜色。

5. 五条曲线并行读取 RGB 曲线之后的同一输入。某条曲线换色不会移动另外四条的取样点。要对换色结果再取样，可另加 Lumetri 实例。
