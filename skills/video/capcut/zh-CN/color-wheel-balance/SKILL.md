---
name: capcut-color-wheel-balance
title: "RGB 分量示波器与一级色轮"
description: "按明暗区域判断偏色，监看中性色的通道高度，分别调节暗部、中灰和亮部。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [色轮, 示波器, RGB 分量, 暗部, 偏色]
sources:
  - title: "How to Use the Color Wheel in CapCut PC Pro · Rebecca Sun"
    url: "https://www.youtube.com/watch?v=KOhyDJU8qsw"
  - title: "【剪映百问百答】调色示波器 · 老张爱叨叨"
    url: "https://www.youtube.com/watch?v=rAsTRngTQRU"
  - title: "剪映色轮调色入门｜一级色轮和LOG色轮有什么区别？亮部、暗部、中灰、偏移一次讲清#剪映教程 · 爱叨叨的老张"
    url: "https://www.youtube.com/watch?v=3BI1huMF_G4"
---

# RGB 分量示波器与一级色轮

RGB 分量示波器将三通道横向排列。画面同一横向位置的中性区域在三通道应接近等高，彩色区域本身会有差异。

1. 从播放器菜单开启 **示波器**。在 **RGB 分量** 中，按横向位置找到三个通道中的同一块中性区域，避开已经截断的纯黑、纯白。

2. 比较同一块灰的高度。只有暗带的绿色高于红蓝时，打开 `调节 > 色轮 > 一级色轮`。

![暗部波形、色轮方向和校正结果](./assets/comparison.svg)

3. 将 **暗部** 中心点向洋红推一点，让这块灰的三条波形逐渐等高。彩色物体不参与对齐。

4. 每次调整后检查相邻明暗区。**中灰** 或 **亮部** 意外偏色时减小调整幅度。全画面同向偏色时可用 **偏移**。
