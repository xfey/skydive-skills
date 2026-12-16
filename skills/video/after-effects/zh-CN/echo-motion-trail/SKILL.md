---
name: after-effects-echo-motion-trail
title: "残影：时间间隔、衰减与合成顺序"
description: "采样过去或未来帧，设置各次残影的强度衰减和叠加顺序。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["残影", "拖尾", "衰减", "预合成"]
sources:
  - title: "在 After Effects 中使用时间效果"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/time-effects.html"
  - title: "After Effects 合成的预合成、嵌套和预渲染"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-compositions/precomposing-and-nesting/precomposing-nesting-pre-rendering.html"
---

# 残影：时间间隔、衰减与合成顺序

残影需要采样到内容本身的变化。常规渲染顺序中，外层位置变换发生在效果之后。

1. 若运动来自图层变换，选动画层按 **Shift+Cmd+C**（Windows **Shift+Ctrl+C**），选 **将所有属性移动到新合成**。素材内部已有运动时可直接采样。

2. 应用 `效果 > 时间 > 残影`。若使用预合成，保持 **折叠变换** 关闭。将无关背景留在采样层之外以保留透明度。

![残影 • 25 帧每秒、当前帧、−0.04 秒、−0.08 秒](./assets/diagram.svg)

3. 延迟一帧时，**残影时间（秒）= −1 ÷ 帧速率**。25 帧/秒时为 **−0.04**。设 **残影数量 6**，当前帧与此前六次采样共跨越 0.24 秒。

4. 设 **起始强度 1、衰减 0.7、残影运算符 > 从前至后组合**，让当前姿态盖在拖尾之上。

5. 将间隔加倍至 **−0.08**，每隔一帧取样。改成正值会采样未来帧，让拖尾跑到运动方向前方。
