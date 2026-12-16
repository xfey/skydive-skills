---
name: premiere-pro-tracked-blur
title: "效果蒙版跟踪：跟踪方向、扩展与遮挡修正"
description: "为效果分配形状蒙版，调整边缘并在跟踪中断处修正路径。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["高斯模糊", "蒙版跟踪", "羽化", "遮挡"]
sources:
  - title: "在 Premiere 中创建蒙版 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/work-with-masks/create-masks-using-shapes.html"
  - title: "在 Premiere 中将效果应用于现有未分配的遮罩"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/work-with-masks/apply-effects-to-existing-unassigned-masks.html"
  - title: "在 Premiere Pro 中调整蒙版属性 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/work-with-masks/adjust-mask-properties.html"
  - title: "在 Premiere 中跟踪蒙版 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/work-with-masks/track-masks.html"
---

# 效果蒙版跟踪：跟踪方向、扩展与遮挡修正

蒙版跟踪让作用区域独立于效果强度变化。选择轮廓分明的帧作为跟踪起点。

1. 按 **Shift+7** 添加支持蒙版的效果，如**高斯模糊**。按 **Shift+5** 打开**效果控件**，选中效果标题。

2. 长按**对象蒙版工具**，选**椭圆蒙版工具**，在**节目监视器**绘制。若蒙版出现在**未分配的蒙版**下，将其拖到目标效果。

![限制在蒙版内的模糊效果](./assets/before-after.png)

3. **扩展**正值外扩、负值内缩。**羽化**柔化边缘，**不透明度**控制覆盖程度。先外扩再羽化，可让中心区域充分受效果影响。

4. 选**向前和向后跟踪所选蒙版**，也可从当前帧单向跟踪。遮挡前停止，在边界附近使用单帧跟踪按钮。

5. 在遮挡前最后一帧校准路径，重现首帧重新定位并继续跟踪。两帧之间若插值漂移，补加路径关键帧。

![遮挡前后各校准一次](./assets/mask-track.svg)
