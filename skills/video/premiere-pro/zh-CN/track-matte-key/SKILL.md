---
name: premiere-pro-track-matte-key
title: "轨道遮罩键：遮罩 Alpha、遮罩亮度与反向"
description: "通过独立轨道的透明度或明暗控制前景可见范围。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["轨道遮罩键", "Alpha", "亮度", "合成"]
sources:
  - title: "Premiere 中的抠像效果"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/effects-and-transitions-library/keying-effects.html"
  - title: "在 Premiere 中向剪辑应用“运动”效果"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/commonly-used-effects/apply-motion-effect.html"
---

# 轨道遮罩键：遮罩 Alpha、遮罩亮度与反向

效果加在要显现的剪辑上，另一条视频轨提供动态遮罩。

1. V1 放背景，V2 放待显现画面，V3 放遮罩。让遮罩覆盖需要的时间范围。

2. 按 **Shift+7** 将**视频效果 > 键控 > 轨道遮罩键**拖到 V2。按 **Shift+5** 在**效果控件**将**遮罩**设为**视频 3**。

3. 透明图形选**合成方式 > 遮罩 Alpha**。不透明像素无论颜色都显示 V2，完全不透明的黑白文件会显示整个 V2。

![三轨亮度遮罩合成](./assets/controls.svg)

4. 明暗图选**遮罩亮度**。白色显示 V2，黑色透出 V1，灰色混合两层。**反向**交换显隐区域。

5. 若遮罩本身盖住合成结果，保留遮罩指定并关闭 V3 轨道输出。给 V3 的**运动**设动画可移动窗口，给 V2 设动画则移动窗口内的画面。
