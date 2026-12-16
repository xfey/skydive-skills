---
name: photoshop-luminosity-masks
title: "用通道建立亮部、暗部和中间调亮度蒙版"
description: "交叉载入选区收窄亮部与暗部，再从全选范围减去两端得到中间调。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [亮度蒙版, 通道, 交叉选区, 中间调, 曲线]
sources:
  - title: "在 Adobe Photoshop 中存储选区和 Alpha 通道模板"
    url: "https://helpx.adobe.com/cn/photoshop/using/saving-selections-alpha-channel-masks.html"
  - title: "Luminosity Masks—Different Masks for Different Tones"
    url: "https://goodlight.us/writing/luminositymasks/luminositymasks-5.html"
  - title: "How To Create Your Own Luminosity Masks - Shutter...Evolve"
    url: "https://www.shutterevolve.com/create-luminosity-masks/"
---

# 用通道建立亮部、暗部和中间调亮度蒙版

蒙版白色处调整完全生效，黑色处不生效，灰色按比例生效。每次存储都用 `选择 > 存储选区`，**通道** 选 **新建**，按下文命名。

1. 打开 `窗口 > 通道`，按住 **Cmd**（Windows **Ctrl**）单击 **RGB 缩略图**，存为 **亮部 1**。保持选区，按住 **Shift+Option+Cmd**（Windows **Shift+Alt+Ctrl**）单击亮部 1 缩略图，与自身交叉，存为 **亮部 2**。原来选中 50% 的像素现在只选中 25%。
2. 按住 **Cmd**（Windows **Ctrl**）单击亮部 1 重新载入。按 **Shift+Cmd+I**（Windows **Shift+Ctrl+I**）执行 `选择 > 反向`，存为 **暗部 1**。按上一步的方法与暗部 1 自身交叉，存为 **暗部 2**。

![亮部和暗部选区与自身交叉后范围收窄](./assets/intersections.svg)

3. 按 **Cmd+A**（Windows **Ctrl+A**）全选。按住 **Option+Cmd**（Windows **Alt+Ctrl**）依次单击亮部 2、暗部 2，减去两端后存为 **中间调 2**。重新全选后改减亮部 1 和暗部 1，可得到较弱的 **中间调 1**。若提示没有超过 50% 的像素被选中，确认即可，灰度选区仍有效。
4. 单击 RGB，再按住 **Cmd**（Windows **Ctrl**）单击中间调 2。在图层面板选 `图层 > 新建调整图层 > 曲线`，选区自动成为蒙版。试用 **128→145**，提亮中间调并保护两端。

![全选后分别减去第一组或第二组亮暗选区得到的两张中间调蒙版](./assets/midtones.svg)
