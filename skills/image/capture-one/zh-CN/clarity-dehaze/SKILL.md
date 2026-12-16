---
name: capture-one-clarity-dehaze
title: "清晰度算法、结构与去雾"
description: "清晰度改变较宽过渡带的反差，结构处理细纹理，去雾还会补偿雾气的颜色。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["清晰度", "结构", "去雾", "阴影色调", "Clarity", "Structure", "Dehaze", "Shadow Tone"]
sources:
  - title: "Adjusting local contrast in the Clarity tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002613998-Adjusting-local-contrast-in-the-Clarity-tool"
  - title: "The Clarity tool overview"
    url: "https://support.captureone.com/hc/en-us/articles/360002605157-The-Clarity-tool-overview"
  - title: "The Dehaze tool overview"
    url: "https://support.captureone.com/hc/en-us/articles/360015551837-The-Dehaze-tool-overview"
---

# 清晰度算法、结构与去雾

清晰度改变较宽过渡带的反差，结构处理细纹理，去雾还会补偿雾气的颜色。

1. 打开**清晰度 > 方法**。**自然**温和增加反差并保护亮部，**经典**作用最轻。负清晰度柔化过渡。

2. **强力（Punch）**增强局部反差并略增饱和度。**中性（Neutral）**提供相近强度并保持饱和度。

![清晰度 (较大尺度的局部反差) · 结构 (细小纹理) · 去雾 (取样雾中的暗部)](./assets/controls.svg)

3. 以 100% 查看，调高**结构**突出细纹，调低则抑制细节。正值过高也会强化颗粒。

4. 提高**去雾 > 数量**减淡雾气。暗部偏色时用**拾取雾霾阴影色调**在带雾暗区取样。局部图层可选 **… > 重新计算雾霾阴影色调**。
