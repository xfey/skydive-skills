---
name: sketch-slice-bounds
title: "切片边界、裁边与组隔离"
description: "按矩形区域导出，排除外部重叠图层，按需保留或裁去透明边距。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["切片", "透明像素", "仅导出组内容", "背景色"]
sources:
  - title: "Importing & exporting"
    url: "https://www.sketch.com/docs/designing/importing-and-exporting/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
  - title: "Athens (2025.1)"
    url: "https://www.sketch.com/changelog/athens/"
---

# 切片边界、裁边与组隔离

用 **Insert → Slice**（E）拖出矩形，或点图层贴合边界。Athens（2025.1）起切片从 **S** 改为 **E**。2026.4 中 **S** 插入 Section 分区。

- 像普通图层一样移动或改切片尺寸。切片会收录矩形内可见的内容，包括从外部跨入的图层。

- 把切片移进目标组，开启 **Inspector → Export Group Contents Only** 排除来自组外的重叠内容。

![切片默认包含重叠的邻层，开启组隔离后将其排除](./assets/slice-bounds.svg)

- **Trim Transparent Pixels** 裁去外围全透明的行列。需要用透明留白统一素材尺寸时保持关闭。

- 用 **Background Color** 在导出时加入底色。不透明底色会填满原来的透明留白。

- 在图层列表把切片命名为 **Icons/Arrow** 会生成 Icons 文件夹和 Arrow 文件。为各倍率添加导出行，再点 **Export Selected**。
