---
name: affinity-photo-tone-mapping
title: "色调映射的压缩与局部对比度"
description: "将扩展明暗值压入显示范围，并控制中间色调、局部细节与 SDR 剪切。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["色调映射", "SDR", "HDR 输入", "色调压缩", "局部对比度"]
sources:
  - title: "Affinity Photo 2 · 对 HDR 图像应用色调映射"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/HDR/hdr_tonemapping.html"
  - title: "Affinity Photo 2 · 使用覆盖"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Raw/usingOverlays.html"
  - title: "Affinity Photo 2 · 角色"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Introduction/about_Personas.html"
---

# 色调映射的压缩与局部对比度

将扩展明暗值压入显示范围，并控制中间色调、局部细节与 SDR 剪切。

1. 选中像素图层，单击 **色调映射角色**。**色调映射** 面板显示默认映射。进入时 RAW 和图像图层可能被栅格化。该角色也接受 8 位和 16 位文档。

2. 提高 **色调压缩** 容纳更宽的输入范围。**曝光** 移动整体明暗，**黑点** 控制暗部剪切，**亮度** 移动中间色调。

![色调映射的压缩与局部对比度 · HDR 输入 · 色调压缩 · 局部对比度](./assets/controls.svg)

3. **局部对比度** 恢复边缘附近的层次。用 **阴影和高亮** 分别调整两端。需要分区校正时，添加画笔覆盖或渐变覆盖，再调整该区域的曝光。

4. **限制为 SDR** 截断仍高于 1 的值。需要限制输出范围时，在调整高亮后启用。**应用** 将映射写入选定图层。
