---
name: photoshop-lens-blur-depth-map
title: "镜头模糊的深度图、模糊焦距与光圈设置"
description: "用 Alpha 通道记录深度，指定合焦灰度并控制虚化、高光和杂色。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [镜头模糊, 深度图, Alpha 通道, 景深, 散景]
sources:
  - title: "在 Photoshop 中使用镜头模糊创建景深效果 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/effects-filters/blur-sharpen-filters/create-depth-of-field-with-lens-blur.html"
  - title: "在桌面版 Photoshop 中创建 Alpha 通道遮罩 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-masks/layer-masks/create-alpha-channel-masks.html"
  - title: "How to Change the focus of a photo in Photoshop, use Depth Maps for depth of field blur - PhotoshopCAFE"
    url: "https://photoshopcafe.com/how-to-change-the-focus-of-a-photo-in-photoshop-use-depth-maps-for-depth-of-field-blur/"
---

# 镜头模糊的深度图、模糊焦距与光圈设置

镜头模糊比较各像素的深度值与 **模糊焦距**。两者相同时保持清晰，差距越大越模糊，最大程度由半径决定。

1. 按 **Cmd+J**（Windows **Ctrl+J**）复制像素层。在 `窗口 > 通道` 点 **创建新通道**，命名 **景深** 并单选。
2. 用 **渐变工具（G）** 的 **经典渐变** 模式，以黑到白表示由近及远。连续深度用渐变，同一距离的平面用等值灰色。
3. 要单独指定主体深度，切回 RGB，选 `选择 > 主体`，再选 **景深** 通道，用对应灰度填充选区。**#808080** 对应 **128**。按 **Cmd+D**（Windows **Ctrl+D**）取消选区。

![深度图，路面渐变，主体灰度 128，合焦平面](./assets/diagram.svg)

4. 切回 RGB，选中像素层副本。打开 `滤镜 > 模糊 > 镜头模糊`，将 **深度图 > 源** 设为保存的通道。单击预览设焦点，或直接输入 **0–255** 的焦距值。
5. 在 **光圈** 中，**半径** 控制模糊大小，**形状** 决定光斑轮廓。提高 **镜面高光 > 阈值** 可把提亮范围收窄到最亮像素。用 **单色** 杂色补回颗粒。

![深度灰度，近处，合焦示例，远处](./assets/settings.svg)

![景深插画前后对比](./assets/before-after.png)
