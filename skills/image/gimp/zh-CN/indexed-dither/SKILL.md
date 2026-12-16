---
name: gimp-indexed-dither
title: "索引色板与抖动"
description: "将副本限制在固定色板内，在渐变中分散量化误差。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["索引", "颜色表", "Floyd–Steinberg", "GIF", "抖动"]
sources:
  - title: "GIMP 3.0 — Indexed mode"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-image-convert-indexed.html"
  - title: "GIMP 3.0 — Colormap Dialog"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-indexed-palette-dialog.html"
  - title: "GIMP 3.0 — Export Image as GIF"
    url: "https://docs.gimp.org/3.0/zh_CN/file-gif-export.html"
---

# 索引色板与抖动

索引像素引用最多 256 项的色板。编辑一项会改变所有引用该索引的像素。

`图像 > 模式 > 索引`

1. 再制 RGB 母版。限制颜色数生成优化色板，或用自定义色板统一颜色。
2. 索引位置需固定时关闭移除未用条目。用于 GIF 时给透明色留出位置。
3. 平涂图形比较无抖动，渐变比较 Floyd–Steinberg 误差扩散。定位抖动可减少帧间噪点。

![连续渐变 · 色板 · 误差扩散](./assets/diagram.svg)

4. 仅在要用二值图案近似柔边时启用透明抖动。GIF 无法保存分数透明度。
5. 转换后在`窗口 > 可停靠对话框 > 颜色表`检查。转回 RGB 可使用更多编辑工具，但无法恢复丢弃的颜色。
