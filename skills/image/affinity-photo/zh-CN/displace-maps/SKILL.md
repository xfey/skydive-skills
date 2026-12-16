---
name: affinity-photo-displace-maps
title: "置换贴图来源与偏移方法"
description: "从文件或下方图层载入置换贴图，控制尺寸、方向与作用色调。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["置换", "畸变", "Sobel", "贴图", "负值", "正值"]
sources:
  - title: "Affinity Photo 2 · 置换"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Filters/filter_displace.html"
  - title: "Affinity Photo 2 · 图层混合范围"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Layers/layerBlendRanges.html"
---

# 置换贴图来源与偏移方法

从文件或下方图层载入置换贴图，控制尺寸、方向与作用色调。

1. 选中要变形的内容，选择 **图层 > 新建实时滤镜图层 > 畸变 > 置换**。在载入贴图前先设 **加载方法**。

2. **Sobel 3x3 强度偏移** 根据明暗产生变化，**红/绿偏移** 则用两个独立颜色通道控制置换。

![置换贴图来源与偏移方法 · 贴图 · 负值 · 正值](./assets/controls.svg)

3. 外部纹理用 **从文件加载贴图**，底层内容用 **从下面的图层加载贴图**。关闭 **缩放以适应** 保留贴图原始尺寸。

4. **力度** 为负值时像素上移，正值时下移。要限定生效的色调，在滤镜图层打开 **混合选项**，压低不需要的范围。
