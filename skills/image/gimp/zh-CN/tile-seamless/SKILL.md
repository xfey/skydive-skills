---
name: gimp-tile-seamless
title: "无缝平铺与环绕位移"
description: "显露边缘接缝，修复两个方向并保存可复用图案。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["无缝平铺", "重复", "中央接缝", "边缘配对", "滤镜"]
sources:
  - title: "GIMP 3.0 — Tile Seamless"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-tile-seamless.html"
  - title: "GIMP 3.0 — Offset"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-layer-offset.html"
  - title: "GIMP 3.0 — Patterns"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-concepts-patterns.html"
---

# 无缝平铺与环绕位移

水平、竖直各环绕位移半个尺寸，可让原来的四个角在中央相遇。

`滤镜 > 映射 > 无缝平铺`

1. 以单个图块工作。比较自动混合与原图，自动处理可能在内部产生重复细节。
2. 手动修复用`图层 > 变换 > 位移`，选择半尺寸位移并环绕移出的像素。
3. 按 **C** 跨过中央接缝克隆。保持外围不动，让新形成的相对两边保持配对。

![重复 · 中央接缝 · 边缘配对](./assets/diagram.svg)

4. 再次位移或并排预览多个副本。检查交点和显眼的重复痕迹。
5. 复制完成的图块，用`编辑 > 粘贴为 > 粘贴为新图案`。在油漆桶填充中启用图案填充并选新资源。
