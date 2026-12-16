---
name: gimp-animation-layers
title: "GIF 与 WebP 动画的帧顺序和延时"
description: "控制逐层时长、帧处置方式与循环播放。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["回放", "GIF", "WebP", "帧延时", "帧处置"]
sources:
  - title: "GIMP 3.0 — Playback"
    url: "https://docs.gimp.org/3.0/zh_CN/plug-in-animationplay.html"
  - title: "GIMP 3.0 — Export Image as GIF"
    url: "https://docs.gimp.org/3.0/zh_CN/file-gif-export.html"
  - title: "GIMP 3.0 — Export Image as WebP"
    url: "https://docs.gimp.org/3.0/zh_CN/file-webp-export.html"
---

# GIF 与 WebP 动画的帧顺序和延时

GIMP 从底层到顶层读取动画。图层名称可附带时长和处置指令。

`滤镜 > 动画 > 回放`

1. 同一画布每帧放一层。开始回放，暂停后逐帧检查顺序和对位。
2. 给图层名加 **(100ms)** 后缀表示十分之一秒。每帧 100 毫秒即 **10 帧/秒**。
3. GIF 独立完整帧用 **(replace)**，累积变化用 **(combine)**。检查透明区域是否拖影。

![底层优先 · 100 毫秒 · 累积显示](./assets/diagram.svg)

4. 用`文件 > 导出为`输入 **.gif** 或 **.webp**，启用动画。设循环与缺省延时。保留逐帧时长时关闭全部帧覆盖。
5. GIF 需有限色板和二值透明，WebP 支持全彩与半透明。重开导出动画检查时长和帧处置。
