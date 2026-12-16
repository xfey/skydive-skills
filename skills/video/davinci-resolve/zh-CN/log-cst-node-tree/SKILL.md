---
name: davinci-resolve-log-cst-node-tree
title: "双 CST 调色流程从索尼 S-Log3 经达芬奇宽色域到 Rec.709"
description: "把相机 Log 转入 DaVinci 宽色域，在两个色彩空间转换节点之间调色，再映射到 Rec.709 Gamma 2.4。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [色彩空间转换, S-Log3, DaVinci 宽色域, 色彩管理, Rec.709]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 调色师指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 9 · Color Management"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "影视飓风 · 一小时上手达芬奇，第十集 调色节点"
    url: "https://www.youtube.com/watch?v=oKFVEz-hsvY"
  - title: "Darren Mostyn · Color Space Transform"
    url: "https://www.youtube.com/watch?v=CtSBVKmHkjU"
---

# 双 CST 调色流程从索尼 S-Log3 经达芬奇宽色域到 Rec.709

本例使用未烧录 LUT 的 **S-Gamut3.Cine / S-Log3** 素材。先核对拍摄记录，同为 S-Log3 的 S-Gamut3 素材需要另一套色域矩阵。

1. 按 **Shift+9** 打开 `项目设置 > 色彩管理`。将 `色彩科学` 设为 `DaVinci YRGB`，`时间线色彩空间` 选 `DaVinci WG/Intermediate`，输出设为 **Rec.709 Gamma 2.4**。此模式下由节点执行转换。
2. 按 **Shift+6** 进入 `调色`，连按三次 **Option+S**（Windows **Alt+S**）添加串行节点。依次标记为 **输入、平衡、风格、输出**，从 `特效` 搜索 `色彩空间转换`，分别拖到首尾节点。

![两端的色彩空间转换包住平衡与风格节点](./assets/tree.svg)

3. 输入节点的 `输入色彩空间` 选 **Sony S-Gamut3.Cine**，`输入伽马` 选 **Sony S-Log3**。输出设为 **DaVinci Wide Gamut / DaVinci Intermediate**。色调映射和色域映射均选 `无`。
4. 输出节点的输入沿用上一步的宽色域和伽马，输出改为 **Rec.709 / Gamma 2.4**。`色调映射方法` 选 `DaVinci`，`色域映射方法` 选 `饱和度压缩`。
5. 保持输出节点启用，在平衡节点调 `偏移` 和 `色温`，在风格节点调对比度。若高光挤成平线，看着 `示波器 > 波形图` 在输出转换前降低曝光，并移除重复的相机转 709 LUT。

![索尼 Log、宽色域与 SDR 的色域和伽马配对](./assets/pairs.svg)
