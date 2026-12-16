---
name: premiere-pro-slow-motion-interpolation
title: "按帧率选择慢动作的帧采样或光流补帧"
description: "计算高帧率素材的无补帧慢放速度，渲染对比光流在遮挡处的表现。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["速度/持续时间", "光流法", "帧采样", "升格", "慢动作"]
sources:
  - title: "在 Premiere 中更改剪辑速度和持续时间 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/change-clip-speed/change-clip-speed-using-the-speedduration-option.html"
  - title: "在 Premiere 中应用时间插值方法 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/change-clip-speed/apply-time-interpolation-methods-to-adjust-clip-speed.html"
  - title: "在 Premiere 中更改剪辑帧速率 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/modify-clip-properties/change-the-frame-rate-of-a-clip.html"
  - title: "在 Premiere 中渲染序列片段 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/render-sequences-for-playback/render-a-section-of-a-sequence.html"
  - title: "Slow Motion, Speed Ramps and Freeze Frames | Premiere Pro Tutorial — Premiere Gal"
    url: "https://premieregal.com/blog/2018/3/28/slow-motion-speed-ramps-and-freeze-frames-premiere-pro-tutorial"
---

# 按帧率选择慢动作的帧采样或光流补帧

60 fps 原片放入 24 fps 序列，速度设为 **24 ÷ 60 = 40%**，正好逐帧播放。

1. 选两秒纯画面，按 **Cmd+R**（Windows **Ctrl+R**）打开**剪辑 > 速度/持续时间**。保持速度与持续时间链接，输入 **40%**，时长变成 5 秒。
2. 选**时间插值 > 帧采样**。若后面的镜头要顺延 3 秒，勾**波纹编辑（移动后续剪辑）**。

![120 帧原片的两种时长](./assets/duration.svg)

3. 改为 **20%** 时，每秒输出只剩 12 帧原始画面。运动轮廓清楚时，试用**光流**生成中间位置。
4. 用 **I / O** 标出动作范围，选**序列 > 渲染入点到出点**。渲染后按 **← / →** 逐帧看交叉的手脚和栏杆边缘。
5. 若轮廓扭曲，试**帧混合**看重影是否可接受，或改回**帧采样**保留清晰重复帧。若无声原片已通过**修改 > 解释素材**按 24 fps 解释，剪辑速度保持 100%。

![半速播放时的四帧输出](./assets/sampling.svg)
