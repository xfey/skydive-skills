---
name: capcut-match-camera-color
title: "色彩匹配与调节属性粘贴"
description: "用参考帧做色彩匹配，微调混合光源下的偏色，再复制调节而保留各镜头构图。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [色彩匹配, 参考帧, 粘贴属性, 白平衡, 多机位]
sources:
  - title: "Step-by-Step Guide: AI Color Match in CapCut PC | How to Copy Movie Color Grading Using Screenshot · Creative Suite Tutorials"
    url: "https://www.youtube.com/watch?v=6zZlVTEsn7o"
  - title: "新手视频调色外挂：一键色彩匹配【剪映教程】 · JimChannel"
    url: "https://www.youtube.com/watch?v=cIzFgwm2YKg"
  - title: "How to Copy and Paste Attributes on CapCut | Mac & PC · Junius Ong"
    url: "https://www.youtube.com/watch?v=LjzmxUGI8XM"
  - title: "20241007 #剪映 #複製屬性 · Gary Kan"
    url: "https://www.youtube.com/watch?v=uSsIe38QirQ"
---

# 色彩匹配与调节属性粘贴

选光线接近的 A 作参考、B 作目标。用两段共有的中性区域区分白平衡偏差和场景本身的颜色变化。

1. 在 `调节 > 基础` 校正 A，选择曝光有代表性、光线稳定的帧。避开转场、过曝和短暂偏色。

2. 选 B，打开 `调节 > 色彩匹配`，取 A 的画面做参考并应用。需要导入图片时，先在播放器菜单对 A **导出静帧画面**。

![两个 B 镜头共用颜色，保留不同缩放](./assets/tracks.svg)

3. 中性区域偏色时降低匹配强度。按 **← / →** 跨切点对比，用 **色温** 修正蓝黄偏差，用 **色调** 修正绿品红偏差。

4. 右键 B **复制属性**。多选同光线的 B 机位片段，右键 **粘贴属性**，只勾 **调节**。版本若不传递色彩匹配，就用同一参考帧补做。

![冷色偏差与匹配后的中性色](./assets/before-after.png)
