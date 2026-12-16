---
name: capture-one-mask-refinement
title: "蒙版显示、反转与边缘优化"
description: "用灰度检查蒙版浓度，用彩色叠层确认边界位置，再调整蒙版形状。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["灰度蒙版", "反转蒙版", "羽化蒙版", "优化蒙版", "栅格化蒙版", "Grayscale Mask", "Invert Mask", "Feather Mask", "Refine Mask", "Rasterize Mask"]
sources:
  - title: "Displaying masked areas"
    url: "https://support.captureone.com/hc/en-us/articles/360002623258-Displaying-masked-areas"
  - title: "Overview of Layers and Masks"
    url: "https://support.captureone.com/hc/en-us/articles/360002601658-Overview-of-Layers-and-Masks"
  - title: "Add a feather to the mask edge"
    url: "https://support.captureone.com/hc/en-us/articles/360002632858-Add-a-feather-to-the-mask-edge"
  - title: "Refining the mask edge"
    url: "https://support.captureone.com/hc/en-us/articles/360002623297-Refining-the-mask-edge"
---

# 蒙版显示、反转与边缘优化

用灰度检查蒙版浓度，用彩色叠层确认边界位置，再调整蒙版形状。

1. 选图层，按 **M** 显示默认红色叠层，按 **⌥M**（Windows **Alt+M**）看灰度。白色完全生效，灰色部分生效，黑色不生效。

2. 右键图层选**反转蒙版**（已绑定时按 **⇧M** / **Shift+M**）。覆盖率 25% 变为 75%。降低图层不透明度则会同时缩放两侧效果。

![M (叠加显示) · 灰度 (白色生效) · 羽化 (柔和边缘) · 反转 (交换内外)](./assets/controls.svg)

3. 以 100% 查看，用**优化蒙版**按边缘修整（半径最高 300 px），或用**羽化蒙版**均匀柔化（最高 100 px）。可从 10 px 起调，硬边用小半径。

4. **栅格化蒙版**将可编辑渐变转为像素。需保留控制柄时先复制图层。对渐变应用优化或羽化时可能提示转换。
