---
name: after-effects-tracked-mosaic
title: "蒙版跟踪：运动模型与局部效果"
description: "选择跟踪方法，修正蒙版路径关键帧，将马赛克限制在跟踪区域内。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["跟踪蒙版", "马赛克", "蒙版路径", "局部像素化"]
sources:
  - title: "使用 After Effects 蒙版跟踪器"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/track-mask/rigid-mask-tracking.html"
  - title: "After Effects 中的风格化效果"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/stylize-effects.html"
  - title: "星美男 AE 公开课 • 46 马赛克跟踪"
    url: "https://www.lookae.com/xmn-ae/"
---

# 蒙版跟踪：运动模型与局部效果

下层提供原画面。先在清晰的上层跟踪，再做像素化。

1. 按 **Cmd+D**（Windows **Ctrl+D**）复制素材。在上层选边缘清晰的一帧，用 **钢笔工具（G）** 沿目标区域绘制闭合蒙版。

2. 选蒙版，执行 `动画 > 跟踪蒙版`。在 **跟踪器 > 方法** 中，平移用 **位置**，刚性运动用 **位置、缩放和旋转**，平面角度变化用 **透视**。

![移动区域、蒙版、跟踪、马赛克](./assets/diagram.svg)

3. 向前跟踪所选蒙版，回到起始帧后向后跟踪。按 **M**，在遮挡处逐帧修正 **蒙版路径**。

4. 给上层加 `效果 > 风格化 > 马赛克`。1920 × 1080 素材用 **水平块 96、垂直块 54** 可得 20 像素方块。块数越少，格子越大。

5. 连按 **MM** 调 **蒙版扩展** 覆盖漏出的边缘。用马赛克时先留出至少一格余量再羽化，让过渡区落在目标之外。

![原始区域  /  跟踪马赛克](./assets/preview.png)
