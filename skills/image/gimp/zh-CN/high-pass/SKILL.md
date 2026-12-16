---
name: gimp-high-pass
title: "高通滤波细节层与反差混合"
description: "把边缘反差分离到灰色层，独立控制不透明度和蒙版。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["高通滤波", "纹理", "柔光", "滤镜"]
sources:
  - title: "GIMP 3.0 — High Pass"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-high-pass.html"
  - title: "GIMP 3.0 — Layer Modes"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-concepts-layer-modes.html"
---

# 高通滤波细节层与反差混合

高通滤波抑制大范围色调变化，反差混合模式将灰色结果转为细节增强。

`滤镜 > 增强 > 高通滤波`

1. 先再制图层，在上方副本执行滤镜。调节时用正常模式查看。
2. 提高标准差，直到所需细节从灰底上显现。不要让大轮廓占主导。
3. 按需提高对比度，观察明暗边是否平衡，有无宽光晕。

![纹理 · 高通滤波 · 柔光](./assets/diagram.svg)

4. 将滤镜层切到**柔光**做轻微增强，或比较更强的**强光**。
5. 降低图层不透明度，加蒙版排除噪声区。保留可编辑滤镜以便更改细节尺度。
