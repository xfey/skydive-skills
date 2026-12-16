---
name: premiere-pro-object-mask-title-reveal
title: "对象蒙版：选区修正、跟踪与不透明度"
description: "增减对象选区，跟踪轮廓并通过不透明度蒙版合成动态前景。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["对象蒙版", "遮挡", "不透明度", "前景", "标题穿插"]
sources:
  - title: "Premiere 中的对象蒙版 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/work-with-masks/object-masking.html"
  - title: "在 Premiere 中优化和合并蒙版 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/work-with-masks/refining-and-combining-masks.html"
  - title: "在 Premiere 中将效果应用于现有未分配的遮罩"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/work-with-masks/apply-effects-to-existing-unassigned-masks.html"
  - title: "在 Premiere 中跟踪蒙版 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/work-with-masks/track-masks.html"
---

# 对象蒙版：选区修正、跟踪与不透明度

把蒙版分配给**不透明度**可抠出主体，分配给某项效果则只限制该效果的范围。

1. 需要前景遮挡时，按住 **Option**（Windows **Alt**）从 V1 向 V3 拖出视频副本。按 **S** 启用吸附并对齐源帧。被遮挡层放在 V2。

2. 选 V3，按 **Shift+5** 在**效果控件**选中**不透明度**。选**对象蒙版工具**，在**节目监视器**悬停到前景主体上，点高亮轮廓。

![中间图层上方的不透明度蒙版](./assets/occlusion.svg)

3. 用 **+** 补选遗漏区域，用 **−** 剔除背景。将未分配的蒙版拖到**不透明度**。**反转**可交换保留区与隐藏区。

4. 从轮廓清晰帧双向跟踪，轮廓变化处修正选区。提供质量选项时，硬边用**锐化**，柔和轮廓试**平滑**。

5. 在交叠处开关 V3。若整幅画面重影，重新对齐 V1、V3 的源帧和缩放。若只有轮廓亮边，略收缩蒙版即可。

![蒙版边缘的遮挡关系](./assets/before-after.png)
