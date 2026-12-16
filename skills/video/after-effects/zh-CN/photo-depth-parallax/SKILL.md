---
name: after-effects-photo-depth-parallax
title: "分层 PSD 导入与 2.5D 视差补偿"
description: "根据图层纵深与摄像机变焦计算缩放和位置，保持投影构图。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["视差", "分层 PSD", "2.5D", "运镜"]
sources:
  - title: "在 After Effects 中准备和导入静止图像"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/import-files/import-still-images/preparing-importing-still-images.html"
  - title: "After Effects 中的摄像机、光和目标点"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-layers/camera-layer/cameras-lights-points-interest.html"
  - title: "School of Motion • Tutorial: Create a 3D Scene from a Photo in After Effects"
    url: "https://schoolofmotion.com/blog/3d-photo-after-effects"
  - title: "星美男 AE 公开课 • 38 空间视差动画、147 PSD 分层导入"
    url: "https://www.lookae.com/xmn-ae/"
---

# 分层 PSD 导入与 2.5D 视差补偿

准备前景、中景和补齐的背景图层。提前修好前景移开后露出的部分。

1. 按 **Cmd+I**（Windows **Ctrl+I**）导入 PSD，按文档尺寸选 **合成**。在生成的合成里让各层锚点都位于整幅画布中心，三层都打开三维开关。

2. 新建 **单节点摄像机**，居中、旋转归零，Z 为 **−1500**。在 **摄像机选项** 设 **变焦 1500 像素**。中景 Z 保持 **0**，缩放 **100%**。

![摄像机横移、前景 −300、中景 0、远景 +600](./assets/diagram.svg)

3. 将背景放到 Z **600**，缩放 **140%**。前景放到 Z **−300**，缩放 **80%**。倍率等于图层到摄像机的轴向距离除以变焦值。

4. 若使用裁过边的图层，先算锚点相对画面中心的 X、Y 偏移，乘同一倍率，再加回中心坐标。在第 0 帧对照原图。

5. 用摄像机 **位置（P）** 在 3 秒内横移 **80 像素**。前景在画面中移得更远。若露边，延展背景或缩短运镜距离。
