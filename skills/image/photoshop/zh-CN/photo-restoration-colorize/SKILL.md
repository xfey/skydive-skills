---
name: photoshop-photo-restoration-colorize
title: "老照片修复的蒙尘与划痕、局部修补与神经滤镜上色"
description: "用蒙版局部去尘，单独修补折痕，再用颜色点引导老照片上色。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [老照片修复, 蒙尘与划痕, 上色, Neural Filters]
sources:
  - title: "在 Photoshop 中应用“蒙尘与划痕”滤镜 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/effects-filters/artistic-stylize-filters/apply-the-dust-and-scratches-filter.html"
  - title: "在 Photoshop 中使用修复画笔工具修饰大面积区域 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/repair-retouch/clean-restore-images/healing-brush-tool.html"
  - title: "在桌面版 Photoshop 中使用 Neural Filters 为图像上色 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/effects-filters/neural-filters/colorize-images-with-neural-filters.html"
  - title: "旧照片，通过PS修复还原损坏的旧照片 - 旧照翻新 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2021/149656.html"
---

# 老照片修复的蒙尘与划痕、局部修补与神经滤镜上色

细小瑕疵与长折痕分开修复。上色层放在修复后的明暗层上方，便于独立调整。

1. 在 RGB 扫描件上按 **Cmd+J**（Windows **Ctrl+J**）复制图层。选 `滤镜 > 杂色 > 蒙尘与划痕`。**阈值 0**，**半径** 从 **1 px** 加到小灰点刚消失。
2. 提高 **阈值** 直到纸纹回来而尘点还没出现。按住 **Option**（Windows **Alt**）单击 **添加图层蒙版**，只在尘点密集处刷白。
3. 在空白层用 **修复画笔工具（J）**，选 **当前和下方图层**。按住 **Option**（Windows **Alt**）单击附近纸面，分段修复折痕。遇到硬边改用仿制图章。

![扫描件翻新，灰尘与折痕，修复明暗，补上颜色](./assets/diagram.svg)

4. 按 **Shift+Option+Cmd+E**（Windows **Shift+Alt+Ctrl+E**）盖印可见图层。选 `滤镜 > Neural Filters`，启用 **上色**，首次使用按提示下载。在预览的衣服和树叶上放颜色点。
5. 输出到 **新建图层**，设为 **颜色** 模式。用蒙版限制溢色。自动推测的颜色可单独改动，保留修复后的明度。

![图层顺序，上色，折痕修复，蒙尘与划痕](./assets/settings.svg)
