---
name: photoshop-star-trails-lighten
title: "星轨合成的变亮混合与最大值堆栈"
description: "用变亮模式叠加连续曝光，局部遮去杂光，地景保留干净单帧。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [星轨, 变亮, 星空摄影, 堆栈]
sources:
  - title: "Photoshop 中的混合模式说明 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/repair-retouch/adjust-light-tone/blending-mode-descriptions.html"
  - title: "在 Photoshop 中创建并处理图像堆叠 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/create-layer-compositions/create-and-process-image-stacks.html"
  - title: "桌面版 Photoshop 中的图像堆叠渲染模式 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/create-layer-compositions/image-stack-rendering-modes.html"
---

# 星轨合成的变亮混合与最大值堆栈

用固定机位、间隔尽量短的连续曝光，统一白平衡，让星星在画面中自然移动。

1. 选 `文件 > 脚本 > 将文件载入堆栈`。关闭自动对齐与创建智能对象，最下方放一张干净地景。
2. 选中底图上方的全部天空层，在 **图层** 中设 **变亮**。不透明度为满值时，各通道输出取 **基色与混合色中的较大值**，逐帧保留最亮采样。
3. 按 **Cmd+G**（Windows **Ctrl+G**）编组，组模式也设 **变亮**。给组加白蒙版，地平线下方刷黑，只露出干净地景。

![星空序列，单张，变亮叠加，遮住地景](./assets/diagram.svg)

4. 逐帧切换可见性，找到飞机光轨所在帧。给该帧加蒙版，只在杂光处刷黑，保留其余星点，避免整片星轨同时断开。
5. 没有杂光的序列也可只把天空各层转为一个智能对象，选 `图层 > 智能对象 > 堆栈模式 > 最大值` 保留通道最亮值。

![曝光堆栈，星空各帧，组蒙版，底图](./assets/settings.svg)
