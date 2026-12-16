---
name: premiere-pro-source-clip-color
title: "用源剪辑效果一次校正同一机位的所有引用"
description: "在源级修复整条素材的白平衡，再在时间轴独立调整个别镜头曝光。"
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

# 用源剪辑效果一次校正同一机位的所有引用

B 机连续录制的一条素材在两版序列中用了 12 次。全部偏冷，只有一处偏暗。

1. 定位 B 机所在轨道，按 **F** 匹配帧，在**项目**找到原始录制文件。若是多机位剪辑，先打开多机位源序列，在内部找到对应机位。
2. 按 **Shift+7** 搜索 **Lumetri 颜色**，把效果直接拖到该项目项上。按 **Shift+5** 打开**效果控件**，切到**源**。

![校正整条素材偏冷问题](./assets/before-after.png)

3. 在**基本校正**对中性灰卡取样，微调**色温**与**色调**。查看同一素材的另一处剪辑，确认已继承校正。
4. 对偏暗的一段，选时间轴实例，给该段单独添加 Lumetri 效果。**曝光度**先试 **+0.3**。切换此实例的效果查看局部变化。
5. 若录到一半换光，**源**上只保留整机恒定偏色的修正。后段光线变化在对应剪辑或限定时长的调整图层上处理。

![源级白平衡与单镜曝光修正](./assets/instances.svg)
