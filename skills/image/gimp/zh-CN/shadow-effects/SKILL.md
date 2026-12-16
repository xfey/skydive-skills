---
name: gimp-shadow-effects
title: "投影偏移与边界扩展"
description: "按透明轮廓定位柔和阴影，避免在图层边缘被截断。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["投影", "轮廓", "偏移", "柔和阴影", "滤镜"]
sources:
  - title: "GIMP 3.0 — Drop Shadow"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-drop-shadow.html"
  - title: "GIMP 3.0 — Long Shadow"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-long-shadow.html"
  - title: "GIMP 3.0 — Layer Effects"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-using-layer-effects.html"
---

# 投影偏移与边界扩展

投影跟随非透明像素。整层不透明会投出矩形。

`滤镜 > 光照和阴影 > 投影`

1. 在透明底上隔离所需形状。关闭合并滤镜，让阴影作为效果附着。
2. 断开 X、Y 偏移链接。X 正值向右，Y 正值向下。都设零可形成居中光晕。
3. 扩大在模糊前扩展投影轮廓。增加模糊半径可柔化，降低不透明度可减淡。

![轮廓 · 偏移 · 柔和阴影](./assets/diagram.svg)

4. 可用时允许扩展输出。阴影需要超出当前画框时另行扩大画布。
5. 连续延伸效果用`滤镜 > 光照和阴影 > 长阴影`，分别调整角度、长度和衰减样式。
