---
name: after-effects-stabilize-motion-lock
title: "稳定运动：单点位移与双点旋转补偿"
description: "在素材层反向补偿跟踪运动，用其余变换属性重新构图。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["稳定运动", "锚点", "双点跟踪", "锁定主体"]
sources:
  - title: "After Effects 中的跟踪和稳定运动工作流程"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/track-motion/tracking-stabilizing-motion-cs5.html"
  - title: "School of Motion • How to Stabilize Footage in After Effects"
    url: "https://schoolofmotion.com/blog/stabilize-footage-in-after-effects"
  - title: "星美男 AE 公开课 • 47 稳定运动"
    url: "https://www.lookae.com/xmn-ae/"
---

# 稳定运动：单点位移与双点旋转补偿

选择静止背景特征可补偿摄像机运动，选择运动主体的特征可锁定该主体。稳定运动将补偿数据写回素材层本身。

1. 在特征清晰的参考帧选中素材。打开 `窗口 > 跟踪器`，点 **稳定运动**，启用 **位置**。

2. 在图层面板用内框框住明显角点。若地平线还左右倾斜，开启 **旋转**，沿同一刚性长边放第二个点。

![反向位移、主体漂移、锚点跟随、主体锁定](./assets/diagram.svg)

3. 向前分析，回到参考帧再向后分析。先修掉跳点再应用。稳定目标保留为素材层本身。

4. 点 **应用**，选 **X 和 Y**。按 **U**，平移补偿写在 **锚点** 上，若勾选旋转也会生成旋转关键帧。

5. 用 **位置（P）** 放置锁定点。拖动时间指示器找到露边最多的一帧，用 **缩放（S）** 刚好盖住边角。若同时跟踪缩放，先嵌套，再放大外层。
