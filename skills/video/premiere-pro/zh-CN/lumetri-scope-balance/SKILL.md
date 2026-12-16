---
name: premiere-pro-lumetri-scope-balance
title: "Lumetri 示波器：亮度波形、RGB 分量与 IRE"
description: "通过亮度边界与中性区域的通道对齐情况区分曝光和偏色问题。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "26.x"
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

# Lumetri 示波器：亮度波形、RGB 分量与 IRE

每幅波形的横轴对应画面水平位置，纵轴代表信号电平。分量图并排显示红、绿、蓝三条通道。

1. 打开**窗口 > Lumetri 示波器**。在面板内右键，启用**波形**并选亮度类型 **Luma**，再开**分量显示（RGB）**。取消**限制信号**以查看越界部分。

2. 在 **窗口 > Lumetri 颜色 > 基本校正** 中用白平衡吸管点击三个通道都有层次的中性区域。过曝像素无法可靠反映偏色。

![灰卡的 RGB 分量对齐](./assets/parade.svg)

3. 比较各分量图中灰卡所在的相同位置。蓝高于红时把**色温**调暖，绿仍偏高就把**色调**往洋红移，直到三段灰卡波形齐平。

4. 用**曝光度**调整中间调，用**白色**和**黑色**调节两端。常规 SDR 中黑位为 0 IRE，参考白为 100 IRE。

5. 高光平顶时降低**高光**。若整段平线仅向下平移，源素材可能已截断。**限制信号**仅影响示波器显示。

![高光保留层次](./assets/before-after.png)
