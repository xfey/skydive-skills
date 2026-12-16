---
name: final-cut-pro-hdr-color-conform
title: "广色域 HDR 项目与颜色符合"
description: "协调资源库处理、项目色彩空间与片段色调映射。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["广色域 HDR", "颜色符合", "HLG", "PQ"]
sources:
  - title: "Apple · 使用广色域 HDR 颜色处理"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver1cd9629a5/mac"
  - title: "Apple · 使用自动颜色管理和颜色符合"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver808063493/mac"
  - title: "Apple · 导出 HDR 文件"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver504d31dd2/mac"
---

# 广色域 HDR 项目与颜色符合

资源库决定工作色域，项目决定渲染输出，颜色符合负责转换不匹配的素材。

1. 选择资源库并按 **⌃⌘J**。点按“修改”并选“广色域 HDR”，使用 Rec. 2020 原色处理。

2. 选择项目并按 **⌘J**，点按“修改”。HDR 选择 Rec. 2020 HLG 或 PQ。同一资源库也可容纳 Rec. 709 项目。

![同一广色域资源库，广色域 HDR、Rec. 709 · SDR、Rec. 2020 · HLG、Rec. 2020 · PQ](./assets/diagram.svg)

3. 先用自动颜色管理。要覆盖自动转换，打开“视频检查器 > 颜色符合 > 类型 > 手动”，选择相应转换类型。

4. 在 HLG 中使用 SDR 时，75% 映射会在参考白以上预留高光空间。SDR 转 PQ 时参考白默认为 203 尼特。

5. 制作 SDR 版时选 Rec. 709 项目和对应 HDR 转 SDR 转换。避免再叠加等效的 HDR 工具转换。交付 HDR 时选兼容的 10 位编解码器。
