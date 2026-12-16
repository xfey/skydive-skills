---
name: premiere-pro-morph-cut
title: "变形剪切：面部跟踪、对齐方式与持续时间"
description: "在面部位置相近的切点两侧控制分析与过渡区间。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["变形剪切", "跳切", "过渡", "面部跟踪"]
sources:
  - title: "Premiere 中的变形剪切概述"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/apply-video-transitions/morph-cut-overview.html"
  - title: "应用变形剪切功能平滑 Premiere 中的跳切"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/apply-video-transitions/apply-morph-cut-to-smoothen-jump-cuts.html"
  - title: "在 Premiere 中调整变形剪切过渡选项"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/apply-video-transitions/morph-cut-transition-options.html"
---

# 变形剪切：面部跟踪、对齐方式与持续时间

变形剪切结合面部跟踪与插值。单张清晰人脸、相似构图与静止背景可提供稳定特征。

1. 将相邻画面放在同一轨道。用**滚动编辑工具**（**N**）在语音停顿附近对齐相近表情，两侧保留源帧余量。

2. 按 **Shift+7** 将**视频过渡 > 溶解 > Morph Cut**（变形剪切）拖到画面切点。节目监视器会提示**后台分析中**。

3. 双击过渡打开**设置过渡持续时间**，可从 10–20 帧起试。短过渡缩短变形可见时间，也减少衔接运动的时间。

![切点附近的分析区间](./assets/controls.svg)

4. 按 **Shift+5** 打开**效果控件 > 对齐方式**。先选**居中于剪切点**，轻拖过渡偏向一侧可改变两边比例。修改会重新触发分析。

5. 分析后按 **← / →** 逐帧查看。口型重叠或背景扭曲时改选切点帧。音频切点另用音频交叉淡化处理。
