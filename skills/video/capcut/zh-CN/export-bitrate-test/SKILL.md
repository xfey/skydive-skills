---
name: capcut-export-bitrate-test
title: "导出码率对比与文件大小估算"
description: "固定分辨率和帧率，按出入点试导两档 H.264 码率，估算整片体积。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [导出, 码率, H.264, 4K, 出入点]
sources:
  - title: "How Do I Export 2K/4K Videos in CapCut?"
    url: "https://www.capcut.com/help/export-videos-in-capcut"
  - title: "How Do I Export a Part or Clip of a Video in CapCut?"
    url: "https://www.capcut.com/help/export-clip-of-video"
  - title: "How To Best Video Export Settings CapCut PC (Easy Guide) · Ash's Tutorials"
    url: "https://www.youtube.com/watch?v=XrbGXdRSmRQ"
  - title: "剪映清晰视频导出参数详解 为什么明明拍摄视频很清晰发布之后总是感觉模糊？今天一个视频讲明白导出和上传那点事！#剪辑教程 · 看点挖掘社"
    url: "https://www.youtube.com/watch?v=wrhZRz1VgGU"
---

# 导出码率对比与文件大小估算

固定分辨率、帧率和编码，对照同一段高运动画面。平均码率决定估算体积，画面复杂度影响压缩瑕疵的可见程度。

1. 在细节密集的镜头前按 **I**，十秒后按 **O**。点 **导出**，确认时长是标出的选区。

2. 以 1080p30 为例，选 **MP4、H.264、1080P、30 帧**。`码率 > 自定义` 设 **8000 Kbps**，再只把码率改成 **16000 Kbps** 导出第二份。

![平均码率加倍，估算体积也加倍](./assets/tracks.svg)

3. 按原尺寸看移动边缘。16 Mbps 时，一分钟视频约 **16 × 60 ÷ 8 = 120 MB**，另计音频。4K 用该分辨率的推荐码率作起点重新对照。

4. 回到正片开头按 **I**，整片结束处按 **O**，核对完整时长后用选定参数导出。试片和正片保持相同目标帧率。
