---
name: after-effects-match-plate-grain
title: "匹配颗粒：噪点取样与输出模式"
description: "从参考层采样噪点，补偿目标层已有颗粒，将匹配结果应用到整帧。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["匹配颗粒", "噪点", "影视合成", "取样"]
sources:
  - title: "在 After Effect 中应用杂色和颗粒效果"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/noise-grain-effects.html"
---

# 匹配颗粒：噪点取样与输出模式

先确定合成元素的尺寸和虚实，再用完整分辨率和 100% 放大率比较纹理。

1. 把背景和合成元素放进同一合成。若元素有缩放，先把所有变换移进预合成，让颗粒按成片尺寸生成。

2. 给元素加 `效果 > 杂色和颗粒 > 匹配颗粒`，将 **噪点源图层** 指向原始素材，先用 **查看模式 > 预览**。

![噪点纹理、实拍背景、干净元素、颗粒匹配](./assets/diagram.svg)

3. 把预览框移到平坦的中间调，和背景里相近亮度的区域对比。若自动取样抓到纹理边缘，改为手动取样，在均匀色块上布点。

4. 元素本身已有颗粒时调高 **补偿现有噪点**。先调颗粒 **大小**，再调 **强度**，避免用更亮的噪点补偿尺寸差异。

5. 切换到 **查看模式 > 最终输出**，让效果覆盖整帧。逐帧比较接缝两侧的颗粒变化。

![干净的合成元素  /  两层颗粒一致](./assets/preview.png)
