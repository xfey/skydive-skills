---
name: capcut-proxy-4k-playback
title: "4K 代理剪辑与预览性能"
description: "区分解码卡顿和特效负担，降低预览开销，检查细节时切回原片。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [代理模式, 性能, 4K, 预览卡顿, 硬件解码]
sources:
  - title: "How to Use Proxies in CapCut PC - Better Performance and Smooth Editing - Lesson 80 CapCut Tutorial · Edit in Minutes - Quick Tutorials"
    url: "https://www.youtube.com/watch?v=UIzwFChWvt8"
  - title: "剪映电脑版 - 如何解决剪映剪辑过程中的卡顿现象 : 代理模式／清除缓存文件／使用新建复合片段 · 桃李芬芳"
    url: "https://www.youtube.com/watch?v=LY5WblG1TL8"
  - title: "【剪映百问百答】监视器模糊和代理模式 · 老张爱叨叨"
    url: "https://www.youtube.com/watch?v=h__jngboi9E"
  - title: "How Do I Export 2K/4K Videos in CapCut?"
    url: "https://www.capcut.com/help/export-videos-in-capcut"
---

# 4K 代理剪辑与预览性能

代理降低原片解码负担，预览质量控制播放分辨率。比较原片和叠加特效后的同一区间，可判断卡顿是否来自特效运算。

1. 从齿轮进 `全局设置 > 性能`，勾选 **代理模式**。可选时用 **720P**，代理目录放在有余量的本地高速盘。部分版本在 **草稿参数** 中开启。

2. 等已导入片段代理生成完。粗剪时从播放器菜单调低 **预览质量**。支持 **硬件解码** 时可单独切换，对比同一段播放。

![同一原片用于低分辨率预览和全分辨率输出](./assets/comparison.svg)

3. 裸片顺畅时，逐条隐藏高负荷特效轨。剪节奏时暂关运动模糊、视频降噪等处理，定剪后恢复。

4. 修蒙版边缘或判断锐度时，关代理并恢复完整预览。保持原片在线，在 **导出** 单独选择 **4K**，按交付分辨率试出一小段。
