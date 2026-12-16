---
name: after-effects-warp-stabilizer-framing
title: "变形稳定器 VFX：稳定方法与取景裁切"
description: "比较平滑运动与无运动，控制局部变形、边缘裁切和自动缩放。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["变形稳定器 VFX", "平滑运动", "取景", "防抖"]
sources:
  - title: "After Effects 中的跟踪和稳定运动工作流程"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/track-motion/tracking-stabilizing-motion-cs5.html"
  - title: "School of Motion • How to Stabilize Footage in After Effects"
    url: "https://schoolofmotion.com/blog/stabilize-footage-in-after-effects"
  - title: "星美男 AE 公开课 • 51 变形稳定器"
    url: "https://www.lookae.com/xmn-ae/"
---

# 变形稳定器 VFX：稳定方法与取景裁切

先在剪辑点拆分素材，每次分析只处理一次连续的摄像机运动。

1. 在切点按 **Shift+Cmd+D**（Windows **Shift+Ctrl+D**）。选中镜头，添加 `效果 > 扭曲 > 变形稳定器 VFX`，等待分析和稳定完成。

2. 摇摄用 **结果 > 平滑运动**，先试 **平滑度 5–10%**。背景特征始终可见、需要固定构图时用 **无运动**。

![取景、原始轨迹、仅稳定、自动缩放](./assets/diagram.svg)

3. 选 **边界 > 取景 > 仅稳定**，观察整个移动边框，找到需要放大最多的一帧。

4. 若 **子空间变形** 让直线扭动，将 **方法** 改为 **位置、缩放和旋转**。前景穿过引起误转时再试 **位置**。

5. 恢复 **稳定、裁切、自动缩放**。查看 **自动缩放** 数值，构图过紧就降低平滑度。要变速时，先把稳定结果预合成，再给外层做时间重映射。
