---
name: affinity-photo-frequency-separation
title: "频率分离的方法与修版图层"
description: "用高斯、中值或双向方法分离纹理与色调，独立编辑两个频段。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["频率分离", "双向", "高斯", "低频率", "高频率", "合成"]
sources:
  - title: "Affinity Photo 2 · 频率分离"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Retouching/retouch_frequencySeparation.html"
  - title: "Affinity Photo 2 · 双向模糊"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Filters/filter_bilateralBlur.html"
  - title: "Affinity Photo 2 · 键盘快捷方式"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 频率分离的方法与修版图层

用高斯、中值或双向方法分离纹理与色调，独立编辑两个频段。

1. 在像素图层上执行 **滤镜 > 频率分离**。在任一预览中拖动设置 **半径**，使低频侧去掉细纹理，同时保留主要边界。

2. **方法** 中的 **高斯** 进行加权平滑，**中值** 更能保留边缘。**双向** 保护高对比边界，增大 **容差** 允许差异更大的邻近像素混合。

![频率分离的方法与修版图层 · 低频率 · 高频率 · 合成](./assets/controls.svg)

3. 应用后在 **图层** 面板选 **低频率**。用模糊或修复画笔均匀大范围明暗和颜色。笔划限制在同一色调区域，避免串色。

4. 按 **F** 切到 **高频率**。用克隆画笔从当前图层取样修正纹理。保留 **线性光** 混合模式以重组频段。再按 **F** 切回。
