---
name: lightroom-classic-white-balance
title: "白平衡取样与跨相机匹配"
description: "白平衡选择器以取样区为中性基准，分别校正色温和色调。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["白平衡", "色温", "色调", "RGB"]
sources:
  - title: "如何在 Lightroom Classic 中调整图像色调和颜色以及如何使用灰度"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/image-tone-color.html"
  - title: "Why won't my white balance sync? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/why-wont-my-white-balance-sync/"
---

# 白平衡取样与跨相机匹配

**修改照片 > 基本 > 白平衡**中，**原照设置**读取拍摄值，**自动**按图像估算。按 **W** 启用白平衡选择器。

1. 悬停在漫反射浅灰区，避开溢出白色和有色反光。打开**显示放大镜**，用**比例**调整取样范围，减少纹理或噪点影响。

2. 点按样本，调整后中性区 R、G、B 百分比应接近。关闭工具栏的**自动关闭**可连续取样。

![色温 · 色调 · 中性样本](./assets/controls.svg)

3. **色温**右移偏暖黄，左移偏冷蓝。**色调**由绿移向洋红。Raw 使用开尔文，JPEG 使用相对刻度。

4. 同机身同光源可同步自定义读数。跨机身分别取样。同步**原照设置**时各图仍使用自己的拍摄值。
