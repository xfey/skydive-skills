---
name: premiere-pro-ultra-key-spill
title: "用超级键清理绿幕遮罩并压制边缘溢色"
description: "查看 Alpha 通道，找回主体细节，再单独处理边缘反绿，避免过度收边。"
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

# 用超级键清理绿幕遮罩并压制边缘溢色

分开判断透明度和边缘颜色。遮罩里纯白的主体，合成后仍可能带绿边。

1. 背景放 V1，绿幕放 V2。按 **Shift+7** 将**视频效果 > 键控 > 超级键**应用到 V2。
2. 按 **Shift+5** 打开**效果控件**。用**键色**吸管在主体旁选有代表性的绿色，避开阴影。将**输出**切到 **Alpha 通道**。

![读懂黑白遮罩](./assets/matte.svg)

3. 在**遮罩生成**略增**容差**容纳不均的绿幕，稍增**基值**清除背景杂点。若深色衣服变灰，提高**阴影**恢复不透明度。
4. 背景应黑、主体应白，柔边允许有灰。**遮罩清理**先试**阻塞 1–3、柔化 1–2**，细发消失就减小。
5. **输出**切回**合成**。在**溢色抑制**中调**降低饱和度**和**范围**，直到绿边消退。在 V1 轮换深浅背景检查光晕。

![从绿幕到合成画面](./assets/before-after.png)
