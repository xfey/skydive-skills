---
name: premiere-pro-lumetri-scope-balance
title: "用亮度波形与 RGB 分量校正采访曝光和白平衡"
description: "按画面位置读波形，对齐灰卡的三个通道，保留 SDR 采访的高光纹理。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["Lumetri 示波器", "RGB 分量", "波形", "IRE", "白平衡"]
sources:
  - title: "在 Premiere 中显示 Lumetri Scopes | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/add-color-effects/display-lumetri-scopes.html"
  - title: "了解 Premiere 中的 Lumetri 示波器 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/add-color-effects/available-lumetri-scopes.html"
  - title: "在 Premiere 中调整基本颜色校正 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/color-correction-fundamentals/basic-color-correction-options.html"
  - title: "Pro Tips for Stunning Color Grading — Premiere Gal"
    url: "https://premieregal.com/blog/2024/5/21/pro-tips-for-stunning-color-grading"
---

# 用亮度波形与 RGB 分量校正采访曝光和白平衡

挑一帧左侧有灰卡、右侧有阳光下白衬衫的画面。波形横轴与画面左右位置对应。

1. 打开**窗口 > Lumetri 示波器**。在面板内右键，启用**波形**并选亮度类型 **Luma**，再开**分量显示（RGB）**。取消**限制信号**以查看越界部分。
2. 在 **Lumetri 颜色 > 基本校正**用白平衡吸管点无反光的灰卡区域，避开镜面高光和已过曝的白布。

![灰卡的 RGB 分量对齐](./assets/parade.svg)

3. 比较各分量图中灰卡所在的相同位置。蓝高于红时把**色温**调暖，绿仍偏高就把**色调**往洋红移，直到三段灰卡波形齐平。
4. 先用**曝光度**调中间调，再用**白色**和**黑色**定两端。此 SDR 镜头可将有纹理的白衣放在 90–95 IRE，暗部褶皱略高于 0。
5. 若白衣形成平顶，降低**高光**。如果只有整条平线下移，可能是原片已经过曝。限制示波器信号只影响显示。

![高光保留层次](./assets/before-after.png)
