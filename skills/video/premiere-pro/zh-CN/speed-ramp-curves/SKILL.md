---
name: premiere-pro-speed-ramp-curves
title: "用时间重映射曲线平滑进出慢动作"
description: "拆分速度关键帧并调贝塞尔手柄，让快速动作平滑减速，再加速离开。"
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

# 用时间重映射曲线平滑进出慢动作

在 25 fps 序列里用 50 fps 的无声镜头。腾空段半速播放，压缩助跑和落地时间。

1. 镜头尾部留空，拉高视频轨。右键剪辑，选**显示剪辑关键帧 > 时间重映射 > 速度**。
2. 在起跳和落地处按住 **Cmd** 单击速度线（Windows **Ctrl** 单击）。中段下拖至 **50%**，两侧上拖至 **200%**。

![拖开速度关键帧形成过渡](./assets/speed-transition.svg)

3. 水平拖开每个速度关键帧的一半，给每段过渡留 **6–10 帧**。最高点附近保留水平速度线。
4. 选中过渡，把蓝色贝塞尔手柄调到两端趋于水平。拉宽过渡会让变速更柔和，整体移动关键帧则改变变速时机。
5. 用 **I / O** 框住变速段，选**序列 > 渲染入点到出点**。改速后重新核对最高点和音乐重拍，链接音频会保持自身速度。

![起跳减速，落地加速](./assets/ramp.svg)
