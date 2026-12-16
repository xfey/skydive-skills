---
name: final-cut-pro-hue-saturation-curves
title: "色相/饱和度曲线与取样范围"
description: "选取一种颜色，分别修改色相、饱和度或亮度。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["色相 vs 色相", "色相 vs 饱和度", "亮度 vs 饱和度"]
sources:
  - title: "Apple · 使用“色相/饱和度曲线”效果"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver463347c6b/mac"
  - title: "Apple · 显示视频观测仪"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver761cad58/mac"
---

# 色相/饱和度曲线与取样范围

曲线名称前一项决定横轴选区，后一项表示调整内容。

1. 在颜色检查器（**⌘6**）选“添加校正 > 色相/饱和度曲线”。用“色相 vs 饱和度”的滴管在检视器取样。

2. 中点上移增强色度，下移减弱所选颜色。将两侧控制点向外移，使邻近色相过渡更柔和。

![色相 vs 饱和度，降低饱和度、加宽过渡](./assets/diagram.svg)

3. 用“色相 vs 色相”改变样本的色相，用“色相 vs 亮度”提亮或压暗该颜色。同一校正中的滴管会选取原始色相。要对新色相取样，另加一项校正。

4. 降低“亮度 vs 饱和度”的左端可降低暗部饱和度。降低“饱和度 vs 饱和度”的右端可压缩高饱和色。

5. 最后一条曲线初始为“橙色 vs 饱和度”。重新取样可更换目标颜色，再按亮度范围调整该色的饱和度。
