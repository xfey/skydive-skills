---
name: photoshop-portrait-eyes-teeth
title: "人像分区蒙版的色相/饱和度与曲线调整"
description: "用色相/饱和度减弱牙齿偏黄，用曲线提亮虹膜，保留瞳孔和眼神光。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [人像精修, 美白牙齿, 虹膜, 选择人物, 眼神光]
sources:
  - title: "使用 Photoshop 选择图像中的人物 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/make-selections/automatic-color-based-selections/make-precise-selections-using-select-people.html"
  - title: "在 Photoshop 中调整色相和饱和度 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/adjust-color/color-corrections/apply-a-hue-or-saturation-adjustment.html"
  - title: "使用曲线调整来调整颜色和色调 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/adjust-color/color-corrections/adjust-color-and-tone-with-curves.html"
---

# 人像分区蒙版的色相/饱和度与曲线调整

用 **选择人物** 建立五官选区。色彩和明度分层调整，分别控制牙齿减黄与虹膜中间调反差。

1. 用 **对象选择工具（W）**，在选项栏点 **选择人物**，选中人脸，识别成功时选 **牙齿**。笑容较小时用 **套索工具（L）** 圈住牙面。
2. 选 `图层 > 新建调整图层 > 色相/饱和度`。选 **黄色**，试 **饱和度 −25**，需要时回到 **全图** 设 **明度 +3**。在蒙版上把嘴唇和牙龈刷黑。
3. 取消选区，在上方加 **曲线**，设 **128 → 145**，混合模式选 **明度**。选中白蒙版，按 **Cmd+I**（Windows **Ctrl+I**）反相。

![局部蒙版，牙面，虹膜下缘，保护瞳孔](./assets/diagram.svg)

4. 用白色柔边 **画笔（B）**，**流量 10%**，在虹膜下半圈顺弧线刷亮，避开瞳孔、深色外缘和已有眼神光。
5. 缩回整张人像，分别降低两层不透明度，让侧牙仍落在阴影里，并保留双眼原有的受光差异。

![人像调整，牙齿，虹膜，虹膜蒙版](./assets/settings.svg)
