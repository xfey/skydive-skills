---
name: premiere-pro-ultra-key-spill
title: "超级键：遮罩生成、遮罩清理与溢色抑制"
description: "采样键色并查看 Alpha 覆盖范围，分别控制遮罩边缘与残留溢色。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["超级键", "绿幕", "溢色抑制", "Alpha", "抠像"]
sources:
  - title: "在 Premiere 中应用和自定义 Ultra Key 效果 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/effects-and-transitions-library/apply-and-customize-chromakey-using-the-ultra-key-effect.html"
  - title: "Premiere 中的 Ultra Key 效果参数 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/effects-and-transitions-library/ultra-key-effect-parameters.html"
  - title: "Tutorial: Green Screen in Premiere Pro — Premiere Gal"
    url: "https://premieregal.com/blog/2016/12/29/green-screen-in-premiere-pro"
---

# 超级键：遮罩生成、遮罩清理与溢色抑制

遮罩控件决定透明度，溢色抑制清除保留像素中的残余键色。

1. 背景放 V1，绿幕放 V2。按 **Shift+7** 将**视频效果 > 键控 > 超级键**应用到 V2。

2. 按 **Shift+5** 打开**效果控件**。用**键色**吸管采样有代表性的幕布色，避开阴影。选**输出 > Alpha 通道**。

![读懂黑白遮罩](./assets/matte.svg)

3. 在**遮罩生成**中提高**容差**可纳入相近颜色。**基值**抑制背景杂点。调整**阴影**恢复变半透明的深色前景。

4. 背景应黑、主体应白，柔边允许有灰。**遮罩清理**先试**阻塞 1–3、柔化 1–2**，细发消失就减小。

5. **输出**切回**合成**。在**溢色抑制**中调**降低饱和度**和**范围**，直到绿边消退。在 V1 轮换深浅背景检查光晕。

![从绿幕到合成画面](./assets/before-after.png)
