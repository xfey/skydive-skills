---
name: after-effects-roto-brush-foreground
title: "Roto 笔刷 3：前景分割、传播与边缘优化"
description: "设置基帧，修正传播，减少遮罩震颤并冻结分割结果。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: [Roto 笔刷 3, 优化边缘, 动态抠像, 减少震颤, 冻结]
sources:
  - title: "After Effects 中的 Roto 笔刷和调整遮罩"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/roto-brush-and-refine-matte/roto-brush/roto-brush-refine-matte.html"
---

# Roto 笔刷 3：前景分割、传播与边缘优化

Roto 笔刷从基帧向指定区间传播前景选区，优化边缘用于估算软边的半透明程度。

1. 使合成帧速率与素材一致，分辨率选 **完整**。双击素材打开 **图层** 面板，选轮廓清晰且具有代表性的一帧作为基帧。

2. 按 **Option+W**（Windows **Alt+W**）启用 **Roto 笔刷工具**，在前景内部画绿色描边。在 **效果控件 > Roto 笔刷和优化边缘** 中将 **版本** 设为 **3.0**。按住 **Option**（Windows **Alt**）拖动，用红色描边减去背景。

![前景加选、背景减选与跨边取样](./assets/strokes.svg)

3. 拖动图层查看器下方的间距条两端，覆盖所需片段。从基帧按 **Page Down / Page Up**，分别向片尾和片头逐帧传播。在首次出错的帧只补画漏选或多选的部分，再继续传播。

4. 长按 Roto 笔刷图标，选 **优化边缘工具**。跨越轮廓刷过，同时覆盖前景和背景像素。在 **Roto 笔刷遮罩** 下调高 **减少震颤** 抑制闪动，若遮罩滞后就调低。

5. 把工作区域设为所需片段，点 **图层** 面板底部的 **冻结** 缓存分割结果。修改描边前再点一次解除冻结。

![以基帧为中心双向传播，在工作区域内修正并冻结](./assets/span.svg)
