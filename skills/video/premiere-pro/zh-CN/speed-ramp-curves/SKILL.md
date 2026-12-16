---
name: premiere-pro-speed-ramp-curves
title: "时间重映射：拆分速度关键帧与贝塞尔变速曲线"
description: "设置分段速度，拉宽过渡区间，用贝塞尔手柄控制加减速。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["时间重映射", "曲线变速", "贝塞尔", "关键帧"]
sources:
  - title: "在 Premiere 中使用时间重映射更改剪辑速度 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/change-clip-speed/change-clip-speed-and-duration-using-time-remapping.html"
  - title: "在 Premiere 中应用时间插值方法 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/change-clip-speed/apply-time-interpolation-methods-to-adjust-clip-speed.html"
  - title: "在 Premiere 中渲染序列片段 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/render-sequences-for-playback/render-a-section-of-a-sequence.html"
  - title: "Slow Motion, Speed Ramps and Freeze Frames | Premiere Pro Tutorial — Premiere Gal"
    url: "https://premieregal.com/blog/2018/3/28/slow-motion-speed-ramps-and-freeze-frames-premiere-pro-tutorial"
  - title: "PR2022创意进阶案例教程-我要自学网"
    url: "https://www.51zxw.net/List.aspx?cid=1285"
---

# 时间重映射：拆分速度关键帧与贝塞尔变速曲线

速度线高度决定播放速率，速度关键帧两半之间的水平距离决定过渡时长。

1. 镜头尾部留空，拉高视频轨。右键剪辑，选**显示剪辑关键帧 > 时间重映射 > 速度**。

2. 在每处变速点按住 **Cmd**（Windows **Ctrl**）单击速度线。上拖区段加速，下拖减速。**100%** 表示正常速度。

![拖开速度关键帧形成过渡](./assets/speed-transition.svg)

3. 水平拖开速度关键帧的一半建立过渡。两半重合时速度突变，两个过渡之间的水平线保持恒速。

4. 选中过渡，把蓝色贝塞尔手柄调到两端趋于水平。拉宽过渡会让变速更柔和，整体移动关键帧则改变变速时机。

5. 用 **I / O** 框住变速段，选**序列 > 渲染入点到出点**。改变速率会移动剪辑内后续源帧的出现时间，链接音频仍保持自身速度。

![减速、恒速与加速区间](./assets/ramp.svg)
