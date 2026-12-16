---
name: capcut-scene-detection-selects
title: "智能分割与片段范围导出"
description: "自动识别成片切点，修正闪光误切，再用出入点单独导出所需镜头。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [智能分割, 镜头识别, 片段提取, 出入点, 片段导出]
sources:
  - title: "How To Detect and Split Scenes Automatically in CapCut - Tutorial · How to with Sonny"
    url: "https://www.youtube.com/watch?v=u7RlCus-Eb0"
  - title: "我用剪映3步完成智能镜头分割，高效剪辑必学技巧 · AI Toolbox"
    url: "https://www.youtube.com/watch?v=sWJocdssPcI"
  - title: "【剪映教学】 “片段导出”和“智能分割”功能结合使用，可以快速提取素材，非常快捷方便。 · 老胡油管研究院"
    url: "https://www.youtube.com/watch?v=GxhfK-jKkKc"
  - title: "How Do I Export a Part or Clip of a Video in CapCut?"
    url: "https://www.capcut.com/help/export-clip-of-video"
---

# 智能分割与片段范围导出

**智能分割** 按成片的画面变化检测切点。硬切有明确边界，叠化中的混合帧需手动裁掉。

1. 右键时间线上的长视频，选 **智能分割**，部分版本显示 **智能镜头分割**。分析完成后再挪动片段。

2. 按 **← / →** 跨过候选切点。遇到闪光灯造成的误切，框选相邻片段 **新建复合片段**，后续整体移动。

![从叠化结束到下一切点单独导出 B 镜头](./assets/tracks.svg)

3. 漏掉的硬切在新画面第一帧按 **Cmd+B**（Windows **Ctrl+B**） 补切。叠化处向内找，直到画面不再混有上一镜。

4. 在可用部分两端按 **I、O** 标出范围，点 **导出**，对照选区时长给镜头命名。下一个镜头重新设两个点。
