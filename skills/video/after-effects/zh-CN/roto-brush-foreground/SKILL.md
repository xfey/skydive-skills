---
name: after-effects-roto-brush-foreground
title: "用 Roto 笔刷 3 分离发丝和手部前景"
description: "在传播首次出错的帧修补选区，优化细边并冻结前景，让字幕从人物身后穿过。"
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

# 用 Roto 笔刷 3 分离发丝和手部前景

按 **Cmd+D**（Windows **Ctrl+D**）复制原片，在两层之间插入字幕。上层只保留人物，挡住身后的部分文字。

1. 让合成帧速率与原片一致，分辨率设为 **完整**。双击上层素材打开 **图层** 面板，找一帧手臂离开躯干、轮廓清晰的画面。
2. 按 **Option+W**（Windows **Alt+W**）切换到 **Roto 笔刷工具**，在人物内部画绿色描边。在 **效果控件 > Roto 笔刷和优化边缘** 中将 **版本** 设为 **3.0**。按住 **Option** 拖动（Windows **Alt**），在手臂空隙内画红色描边减去背景。

![人物内画绿色加选线，空隙画红色减选线，发丝处跨边刷](./assets/strokes.svg)

3. 拖动图层查看器下方的间距条两端，覆盖所需片段。从基帧按 **Page Down / Page Up**，分别向片尾和片头逐帧传播。在首次出错的帧只补画漏选或多选的部分，再继续传播。
4. 长按 Roto 笔刷图标，选 **优化边缘工具**。沿头发边缘刷过，让笔刷同时覆盖发丝和邻近背景。在 **Roto 笔刷遮罩** 下调高 **减少震颤** 以消除闪动，手指边缘跟不上时调低。
5. 把工作区域设为所需片段，点 **图层** 面板底部的 **冻结** 缓存分割结果。修改描边前再点一次解除冻结。

![以基帧为中心双向传播，在工作区域内修正并冻结](./assets/span.svg)
