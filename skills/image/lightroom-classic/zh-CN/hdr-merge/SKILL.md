---
name: lightroom-classic-hdr-merge
title: "HDR 照片合并、对齐与消除伪影"
description: "HDR 合并把包围曝光合成可编辑的 DNG，分别控制移动伪影与色调调整。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["照片合并", "HDR", "消除伪影", "自动对齐"]
sources:
  - title: "Lightroom Classic 中的 HDR 照片合并"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/hdr-photo-merge.html"
  - title: "Keyboard shortcuts for Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/introduction-to-lightroom-classic/keyboard-shortcuts.html"
---

# HDR 照片合并、对齐与消除伪影

选中构图相同、暗帧保留高光而亮帧保留暗部的照片。按 **Control+H**（Windows **Ctrl+H**）打开**照片 > 照片合并 > HDR**。

1. 手持轻微偏移时选**自动对齐**。固定机位可比较关闭时的效果。**自动设置**（帮助中也称**自动调整色调**）只决定初始调整，之后仍能修改。

2. **消除伪影量**先选**无**。移动轮廓出现重影或半透明时，依次试**低**、**中**、**高**，用能消除重影的最低档。

![−2 EV · 0 EV · +2 EV](./assets/controls.svg)

3. 打开**显示伪影消除叠加**。标记区更依赖单帧数据，面积太大可能显出局部噪点。放大观察运动边缘。

4. 勾选**创建堆叠**再点**合并**，DNG 位于源片上方。按 **Control+Shift+H**（Windows **Ctrl+Shift+H**）沿用设置跳过预览。HDR 显示输出需另行开启。
