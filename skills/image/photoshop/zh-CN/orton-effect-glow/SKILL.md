---
name: photoshop-orton-effect-glow
title: "奥顿效果与风光柔光"
description: "用高斯模糊和剪贴色阶制作柔焦副本，以低不透明度叠回清晰原片并局部保留细节。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [奥顿效果, 柔焦, 梦幻光晕, 高斯模糊, 色阶, Orton]
sources:
  - title: "在桌面版 Photoshop 中创建和管理剪贴蒙版"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-masks/layer-masks/create-and-manage-clipping-masks.html"
  - title: "在 Photoshop 中应用和管理智能滤镜"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/effects-filters/smart-filters/apply-and-manage-smart-filters.html"
  - title: "Give Your Photo A Dreamy Look Using The Orton Effect - Shutter...Evolve"
    url: "https://www.shutterevolve.com/give-your-photo-a-dreamy-look-using-the-orton-effect/"
  - title: "Photoshop Secret How to Create a Dreamy Orton Effect - Shutter...Evolve"
    url: "https://www.shutterevolve.com/photoshop-secrets-create-an-orton-effect/"
---

# 奥顿效果与风光柔光

适合逆光树林和雾中山脊。模糊半径决定光扩散多远，不透明度决定清晰细节能透出多少。

1. 按 **Cmd+J**（Windows **Ctrl+J**）复制照片。多图层画面可改在顶部按 **Shift+Option+Cmd+E**（Windows **Shift+Alt+Ctrl+E**）盖印可见图层。命名为 **柔焦**。
2. 选 `图层 > 智能对象 > 转换为智能对象`，再选 `滤镜 > 模糊 > 高斯模糊`。2400 万像素照片从 **15–30 像素** 试起，让小树叶融成柔和色块，同时保留树冠轮廓。
3. 在柔焦层上方选 `图层 > 新建调整图层 > 色阶`。按 **Option+Cmd+G**（Windows **Alt+Ctrl+G**）或选 `图层 > 创建剪贴蒙版`，让色阶只作用于柔焦层。RGB **输入色阶** 先设 **35 / 1.00 / 215**，补回模糊损失的反差。

![剪贴色阶只影响模糊的智能对象，下方原片保持清晰](./assets/stack.svg)

4. 柔焦层保持 **正常**，**不透明度** 降到 **10–20%**。可临时调至 **28%** 看清扩散范围。下方插画用 **40%** 突出效果。双击 **智能滤镜** 下的 **高斯模糊** 可改半径。
5. 选中柔焦层，点 **添加图层蒙版**。在这张图层蒙版上用黑色画笔以 **20–40% 流量** 刷回前景树枝或文字。若刷在智能滤镜蒙版上，剪贴色阶的反差仍会保留。

![收紧模糊层的输入色阶，输出端点不动](./assets/levels.svg)

![山景插画应用较强奥顿柔光前后的对比](./assets/before-after.png)
