---
name: after-effects-time-remap-speed-ramp
title: "时间重映射：速度曲线与帧混合插值"
description: "建立源时间与合成时间的映射，用曲线控制变速，选择帧混合方式。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: [时间重映射, 曲线变速, 值图表, 像素运动, 帧混合, 升格]
sources:
  - title: "时间拉伸和时间重映射"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/time-stretching-and-time-remapping/time-stretching-time-remapping.html"
  - title: "After Effects 中的关键帧插值"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/animation-keyframes/keyframe-interpolation.html"
  - title: "School of Motion • Quick Tip: Time Remapping in After Effects"
    url: "https://schoolofmotion.com/blog/time-remapping-in-after-effects"
  - title: "Video Copilot • Time Remapping"
    url: "https://www.videocopilot.net/basic/06"
---

# 时间重映射：速度曲线与帧混合插值

时间重映射关键帧把合成时间与源时间配对。移动关键帧可改变源帧的出现时间，修改数值则改变所读取的源帧。

1. 选中视频，按 **Option+Cmd+T**（Windows **Alt+Ctrl+T**）执行 `图层 > 时间 > 启用时间重映射`。保留自动生成的首尾关键帧。

2. 在每个变速边界点 **时间重映射** 旁的菱形添加关键帧。在时间轴水平拖动关键帧，可重新分配时长并保留对应的源时间。

![原片第 24 和 36 帧分别对齐合成第 12 和 60 帧](./assets/mapping.svg)

3. 按 **Shift+F3** 选 **编辑值图表**。播放倍率等于源时间变化量除以合成经过的时间。帧率相同时，将 **12** 个源帧拉长至 **48** 个合成帧，播放倍率为 **0.25 倍**。

4. 选中变速交界的关键帧，执行 `动画 > 关键帧插值`，将 **时间插值** 设为 **连续贝塞尔曲线**。调节成对手柄使斜率平滑过渡。上升段正放，水平段定格，下降段倒放。

![两个交界处的切线平顺衔接，源时间持续向前](./assets/ramp.svg)

5. 选 `图层 > 帧混合 > 像素运动` 并打开时间轴的 **启用帧混合**。**像素运动** 根据运动矢量估算新帧，**帧混合** 混合相邻帧，可避开遮挡处的矢量扭曲。
