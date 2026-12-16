---
name: gimp-layer-alpha
title: "透明通道、锁定与载入选区"
description: "擦出透明区域，重着色时保留覆盖度，并载入现有轮廓。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["添加透明通道", "锁定透明通道", "透明通道到选区", "透明", "图层合成"]
sources:
  - title: "GIMP 3.0 — Add Alpha Channel"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-layer-alpha-add.html"
  - title: "GIMP 3.0 — Alpha to Selection"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-layer-alpha-selection-replace.html"
---

# 透明通道、锁定与载入选区

透明通道记录每个像素的透明信息。图层不透明度在合成时作用于整层。

`图层 > 透明 > 添加透明通道`

1. 单个普通图层上若命令变灰，可到通道中确认是否已有透明通道。
2. 用`编辑 > 清除`清除选区内容。有透明通道且未锁定时，下方无其他图层遮挡处可看到棋盘格。
3. 用`图层 > 透明 > 透明通道到选区`载入不透明区域和半透明边缘。

![不透明 · 透明区域 · 透明通道选区](./assets/diagram.svg)

4. 重新着色时先取消选区，再在锁定栏启用**锁定透明通道**。绘画会改变颜色并保留原有覆盖度。
5. 擦除前解除锁定。移除透明通道会用背景色填补透明区域。
