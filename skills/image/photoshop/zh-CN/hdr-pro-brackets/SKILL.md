---
name: photoshop-hdr-pro-brackets
title: "合并到 HDR Pro、消除重影与色调映射"
description: "合并包围曝光生成 32 位母版，降低位深时分别控制高光与阴影压缩。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [HDR Pro, 包围曝光, 消除重影, 色调映射]
sources:
  - title: "在 Photoshop 中将照片合并为 HDR 图像 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/adjust-color/hdr-and-channel-manipulation/merge-photos-into-an-hdr-image.html"
  - title: "在 Photoshop 中将 HDR 图像转化为更低位深度 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/adjust-color/hdr-and-channel-manipulation/convert-an-hdr-image-to-a-lower-bit-depth.html"
---

# 合并到 HDR Pro、消除重影与色调映射

以 **1–2 EV** 为间隔改变快门速度做包围曝光。固定光圈和 ISO，保持景深与噪点特性一致。

1. 选 `文件 > 自动 > 合并到 HDR Pro`，载入包围曝光组。机位有轻微偏移时勾选 **尝试自动对齐源图像**。
2. 画面有运动区域时勾选 **消除重影**，单击该区域细节最完整的缩略图切换参考帧。绿框标出当前参考帧。
3. 母版选 **32 位**。取消 **在 Adobe Camera Raw 中完成色调调整**，保留未映射的数据。白点滑块只影响预览。

![包围曝光，−2 EV · 高光，0 EV · 中间调，+2 EV · 阴影](./assets/diagram.svg)

4. 在副本选 `图像 > 模式 > 16 位/通道`。**局部适应** 分区调整对比度。用 **高光** 和 **阴影** 恢复明暗两端的细节。
5. 在 **边缘发光** 中，**半径** 控制局部区域大小。高反差边缘出现光晕时降低 **强度**。

![合并到 HDR Pro，运动细节，母版，输出](./assets/settings.svg)
