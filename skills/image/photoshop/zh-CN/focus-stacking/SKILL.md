---
name: photoshop-focus-stacking
title: "景深合成的自动对齐与自动混合图层"
description: "对齐焦点包围照片，用堆叠图像合并清晰区并修补自动生成的蒙版。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [景深合成, 自动混合图层, 微距, 焦点堆栈]
sources:
  - title: "创建具有扩展景深的复合图像 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-masks/blend-images/create-a-composite-with-extended-depth-of-field.html"
  - title: "在 Photoshop 中自动对齐图像图层 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/create-layer-compositions/align-image-layers.html"
  - title: "Focus stacking and Face-Aware Liquify — PhotoshopCAFE"
    url: "https://photoshopcafe.com/live-4-change-color-anything-photoshop-focus-stacking-face-aware-liquify/"
---

# 景深合成的自动对齐与自动混合图层

从近到远逐步移焦，让相邻清晰区有重叠。固定机位、光圈和曝光。

1. 选 `文件 > 脚本 > 将文件载入堆栈`，添加各帧，不勾选 **载入图层后创建智能对象**。
2. 选中所有像素层，执行 `编辑 > 自动对齐图层`，选 **自动**，补偿移焦引起的轻微倍率变化。
3. 按 **Cmd+G**（Windows **Ctrl+G**）编组，再按 **Cmd+J**（Windows **Ctrl+J**）复制组，隐藏原组。展开副本，选中组内全部图层。

![清晰区域，近焦，远焦，合成](./assets/diagram.svg)

4. 选 `编辑 > 自动混合图层`，选 **堆叠图像**，勾选 **无缝色调和颜色**。边缘透明区留到最后裁切。
5. 在 **100%** 下从对齐原组找出局部清晰的一帧，复制到混合结果上方并显示。按住 **Option**（Windows **Alt**）单击 **添加图层蒙版**，用白色刷回漏掉的轮廓。

![图层顺序，局部补边，自动混合，对齐原组](./assets/settings.svg)
