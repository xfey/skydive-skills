---
name: bambu-studio-spiral-vase
title: "旋转花瓶与连续抬升"
description: "把单一轮廓转为连续上升的单墙并保留实心底部。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["其他", "特殊模式", "旋转花瓶", "墙层数", "顶部壳体层数", "稀疏填充密度"]
sources:
  - title: "Bambu Lab Wiki · 旋转花瓶"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/spiral-vase"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 旋转花瓶与连续抬升

**准备 → 工艺 → 其他 → 特殊模式 → 旋转花瓶**。选每个截面只有一条连续外轮廓的实心外形。

- 确认参数调整。**墙层数**变为 1，**顶部壳体层数**变为 0，**稀疏填充密度**变为 0%。

- **强度 → 底部壳体层数**仍控制实心底部。之后喷嘴每绕一圈逐渐上升，避免逐圈形成独立接缝。

![逐层闭环 / 连续上升](./assets/controls.svg)

- 要增加壁厚，可在喷嘴能力内调**质量 → 线宽 → 外墙**。已有空腔的网格可能引入第二条轮廓。

- 在**预览**跟踪底部上方的过渡。独立孤岛、内隔板或必须跳转的分叉均不满足单路径条件。
