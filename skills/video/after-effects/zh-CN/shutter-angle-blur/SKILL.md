---
name: after-effects-shutter-angle-blur
title: "运动模糊：快门角度、相位与采样"
description: "为变换动画设置曝光窗口，或根据素材像素估算运动模糊。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["运动模糊", "快门角度", "快门相位", "像素运动模糊"]
sources:
  - title: "After Effects 中分类的动画工具"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/assorted-animation-tools/assorted-animation-tools.html"
  - title: "在 After Effects 中使用时间效果"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/time-effects.html"
  - title: "School of Motion • Should You Use Motion Blur in After Effects?"
    url: "https://schoolofmotion.com/blog/motion-blur-after-effects"
---

# 运动模糊：快门角度、相位与采样

图层每帧匀速移动 80 像素，快门角度 180° 时拖影约长 40 像素。

1. 给 **位置** 做线性动画。开启图层的 **运动模糊** 和时间轴上方的合成运动模糊总开关。开关隐藏时按 **F4**。

2. 按 **Cmd+K**（Windows **Ctrl+K**）打开 **合成设置**。在 **高级** 中设 **快门角度 180°、快门相位 −90°**。

![居中曝光、90° • −45°、180° • −90°、360° • −180°](./assets/diagram.svg)

3. 相位取角度的负一半，可使曝光窗口对准当前帧中心。**90° / −45°** 产生较短拖影，**360° / −180°** 对应整帧曝光。

4. 快速三维旋转产生重边时，将 **每帧采样数** 从 **16** 提至 **32**。二维自适应采样不足时调高 **自适应采样限制**。

5. 素材内部已经录下的运动用 `效果 > 时间 > 像素运动模糊`，设 **快门控制 > 手动**。在物体交错处检查运动矢量估算造成的边缘撕裂。

![90° 快门  /  360° 快门](./assets/preview.png)
