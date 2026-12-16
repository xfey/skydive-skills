---
name: photoshop-median-stack-cleanup
title: "堆栈模式的中间值去重影与平均值降噪"
description: "把连拍对齐后转为智能对象，按通道计算中间值去人或平均值降噪。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [中间值, 平均值, 堆栈模式, 降噪, 去路人]
sources:
  - title: "在 Photoshop 中创建并处理图像堆叠 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/create-layer-compositions/create-and-process-image-stacks.html"
  - title: "桌面版 Photoshop 中的图像堆叠渲染模式 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/create-layer-compositions/image-stack-rendering-modes.html"
---

# 堆栈模式的中间值去重影与平均值降噪

堆栈模式逐像素、逐通道计算已对齐的非透明样本。**中间值** 抑制离群值，**平均值** 计算全部有效样本的算术平均。

1. 用 `文件 > 脚本 > 将文件载入堆栈` 载入 **7–15** 张曝光一致的照片，每张一层。全选图层，执行 `编辑 > 自动对齐图层`，选 **自动**。
2. 选 `图层 > 智能对象 > 转换为智能对象`，再选 `图层 > 智能对象 > 堆栈模式 > 中间值`。要去掉移动物体，每处静止背景应在过半帧中可见。

![单通道样本，38 · 40 · 41 · 41 · 220，中间值 41，平均值 76](./assets/diagram.svg)

3. 静态画面改用 **平均值**。平均 **N** 张独立曝光后，随机噪声幅度约为原来的 **1/√N**。移动细节会形成拖影。
4. 仍有残影时双击智能对象。裁切前全选并拷贝干净帧，回主文档选 `编辑 > 选择性粘贴 > 原位粘贴`，加黑蒙版，只刷出干净区域。

![堆栈模式，短暂遮挡，随机噪声，持续遮挡](./assets/settings.svg)

![中间值堆栈插画前后对比](./assets/before-after.png)
