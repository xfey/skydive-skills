---
name: gimp-dodge-burn
title: "变亮/变暗的色调范围"
description: "逐次累积局部明暗变化，限定响应的色调区间。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["变亮/变暗", "变暗", "柔边笔刷", "变亮", "绘画文字"]
sources:
  - title: "GIMP 3.0 — 减淡/加深"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-dodge-burn.html"
  - title: "GIMP 3.0 — Layer Modes"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-concepts-layer-modes.html"
---

# 变亮/变暗的色调范围

变亮提高亮度，变暗压低亮度。反复绘制会在当前对象上累积。

`工具 > 绘画工具 > 变亮/变暗`，快捷键 **Shift+D**

1. 直接编辑时先再制像素图层。选柔边笔刷，直径大于过渡区域。
2. 选阴影、中间调或高光，让对应范围更容易受影响。
3. 曝光从 **5–10%** 附近开始。连续移动，分次松开查看累积强度。

![变暗 · 柔边笔刷 · 变亮](./assets/diagram.svg)

4. 按住 **Cmd**（Windows/Linux 为 **Ctrl**）临时切换变亮和变暗。
5. 需独立控制时新建透明柔光层，用低不透明度画笔涂白或黑，之后再调图层不透明度。
