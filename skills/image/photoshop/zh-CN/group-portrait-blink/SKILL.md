---
name: photoshop-group-portrait-blink
title: "自动对齐图层与差值配准修补连拍局部"
description: "对齐相邻帧，用差值检查局部重合度，再用蒙版替换细节，适用于合影闭眼修复。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [合影, 闭眼修复, 自动对齐图层, 差值]
sources:
  - title: "在桌面版 Photoshop 中将图像合成为一张多人纵向照片 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-masks/blend-images/combine-multiple-images-into-group-portrait.html"
  - title: "在 Photoshop 中自动对齐图像图层 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/create-layer-compositions/align-image-layers.html"
  - title: "Photoshop 中的混合模式说明 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/repair-retouch/adjust-light-tone/blending-mode-descriptions.html"
---

# 自动对齐图层与差值配准修补连拍局部

选光线与视角接近的两帧。自动对齐可校正机位变化，移动的主体可能仍需局部配准。

1. 选 `文件 > 脚本 > 将文件载入堆栈`。将补片来源帧置于底图上方。选中两层，执行 `编辑 > 自动对齐图层`。仅平移选 **重新定位**，有透视变化选 **自动**。
2. 上层设 **差值**，相同像素显示为黑色。放大到 **100%**，用 **移动工具（V）** 配合方向键微调，消除修补区周边的双边。
3. 若仍有角度偏差，按 **Cmd+T**（Windows **Ctrl+T**）围绕固定参照点旋转。修复闭眼时，先对齐鼻梁和太阳穴。恢复 **正常** 模式。

![双帧配准，闭眼，睁眼帧蒙版，修复后](./assets/diagram.svg)

4. 按住 **Option**（Windows **Alt**）单击 **添加图层蒙版**。用白色 **画笔（B）** 刷出双眼，让过渡落在平整皮肤上，避开眼皮和镜框。
5. 补片偏亮时，加 **曲线** 并按 **Option+Cmd+G**（Windows **Alt+Ctrl+G**）剪贴，匹配蒙版两侧肤色。

![对齐参照，背景，太阳穴，眼眶](./assets/settings.svg)
