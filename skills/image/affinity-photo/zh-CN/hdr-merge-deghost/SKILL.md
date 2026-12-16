---
name: affinity-photo-hdr-merge-deghost
title: "32 位 HDR 合并与去除虚影"
description: "对齐包围曝光序列，比较去除虚影前后的合并结果，并保留线性 HDR 输出。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["色调映射", "自动删除虚影", "包围曝光", "新建 HDR 合并", "源"]
sources:
  - title: "Affinity Photo 2 · 合并到 32 位 HDR"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/HDR/hdr_merging.html"
  - title: "Affinity Photo 2 · 对 HDR 图像应用色调映射"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/HDR/hdr_tonemapping.html"
  - title: "Affinity Photo 2 · 源面板"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Panels/sourcesPanel.html"
---

# 32 位 HDR 合并与去除虚影

对齐包围曝光序列，比较去除虚影前后的合并结果，并保留线性 HDR 输出。

1. 打开 **文件 > 新建 HDR 合并** 并 **添加** 包围曝光图像。位置与大小变化用 **缩放**，视点偏移用 **透视**。

2. 各次曝光之间有运动时勾选 **自动删除虚影**。按需使用 **降噪**。合并生成 32 位浮点文档。

![32 位 HDR 合并与去除虚影 · 包围曝光 · 新建 HDR 合并 · 源](./assets/controls.svg)

3. 保留 **对 HDR 图像应用色调映射** 会自动进入 **色调映射角色**。取消后可在 Photo 中手动修补。启用去虚影时，**源** 同时包含原始和已校正的合成结果。

4. 在 **源** 中选择取样版本，关闭 **切换源预览**，用 **克隆画笔工具** 涂到合并结果上。导出 **OpenEXR** 保留不受限的线性值，或另做色调映射版本供普通显示器使用。
