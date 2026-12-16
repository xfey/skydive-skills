---
name: after-effects-time-remap-speed-ramp
title: "用时间重映射做连续的快慢速转场"
description: "将素材帧对齐新的节拍，用值图表平滑变速点，再用像素运动补帧。"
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

# 用时间重映射做连续的快慢速转场

以从零开始的 **24 fps、4 秒** 视频和同帧率合成为例。把原片中间的 12 帧拉长到 2 秒，镜头仍在第 4 秒切出。

1. 选中视频，按 **Option+Cmd+T**（Windows **Alt+Ctrl+T**）执行 `图层 > 时间 > 启用时间重映射`。保留自动生成的首尾关键帧。
2. 移动关键帧前，先在第 **24** 和 **36** 帧点 **时间重映射** 属性旁的菱形添加关键帧。先把第二个内部关键帧拖到 **60**，再把第一个拖到 **12**。在时间轴中水平拖动，保留源时间值。

![原片第 24 和 36 帧分别对齐合成第 12 和 60 帧](./assets/mapping.svg)

3. 按 **Shift+F3**，选 **编辑值图表**。斜率表示播放速度。三段线性区间的平均速度分别为 **2 倍、0.25 倍、1.67 倍**。
4. 选中两个内部关键帧，选 `动画 > 关键帧插值`，将 **时间插值** 设为 **连续贝塞尔曲线**。在两个交界处调整成对手柄，让切线顺着中段的缓坡。保持曲线上升，水平段会定格，下降段会倒放。

![两个交界处的切线平顺衔接，源时间持续向前](./assets/ramp.svg)

5. 在视频层选 `图层 > 帧混合 > 像素运动`，同时打开时间轴顶部的 **启用帧混合**。若交叉的肢体扭曲，改试 `图层 > 帧混合 > 帧混合`。若素材在预合成中，进入内层对视频层变速并补帧。
