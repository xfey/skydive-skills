---
name: premiere-pro-source-clip-color
title: "源剪辑效果：共享 Lumetri 与实例校正"
description: "通过源剪辑、时间轴实例与调整图层控制颜色校正的作用范围。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["源剪辑", "Lumetri", "白平衡", "多机位"]
sources:
  - title: "在 Premiere 中对源片段应用效果 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/apply-video-effects/apply-effects-to-source-clips.html"
  - title: "在 Premiere 中创建和编辑多个 Lumetri Color 效果 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/color-correction-fundamentals/create-and-edit-multiple-lumetri-color-effects.html"
  - title: "在 Premiere 中调整基本颜色校正 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/color-correction-fundamentals/basic-color-correction-options.html"
  - title: "在 Premiere 中使用轨道定位 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/intro-to-editing/work-with-clips-on-the-timeline-using-track-targeting.html"
  - title: "How to Edit and Color Grade Multi-Camera Video Edits in Adobe Premiere Pro — Premiere Gal"
    url: "https://premieregal.com/blog/2020/1/28/how-to-color-grade-multi-camera-video-edits-in-adobe-premiere-pro"
---

# 源剪辑效果：共享 Lumetri 与实例校正

源效果先于时间轴剪辑效果处理，同一项目项在不同序列中的引用都会继承源效果。

1. 定位视频轨，按 **F** 匹配帧，在**项目**找到源素材。多机位剪辑需打开多机位源序列，定位内部机位素材。

2. 按 **Shift+7** 搜索 **Lumetri 颜色**，把效果直接拖到该项目项上。按 **Shift+5** 打开**效果控件**，切到**源**。

![源级白平衡校正前后](./assets/before-after.png)

3. 在**基本校正**对中性灰卡取样，微调**色温**与**色调**。查看同一素材的另一处剪辑，确认已继承校正。

4. 局部调整时，选中时间轴实例，另加 Lumetri 效果并调**曝光度**。旁路该实例效果，源级校正仍生效。

5. 跨多个源的连续区间可在上方修剪调整图层。修改**源**则影响该素材的所有引用，包括之后新插入的片段。

![源级白平衡与单镜曝光修正](./assets/instances.svg)
