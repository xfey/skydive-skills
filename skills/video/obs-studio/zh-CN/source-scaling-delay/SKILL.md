---
name: obs-studio-source-scaling-delay
title: "源缩放与渲染延迟"
description: "在后续滤镜前缩放源，按实测帧差延迟提前到达的画面。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["缩放/纵横比", "渲染延迟", "缩放算法"]
sources:
  - title: "Scaling/Aspect Ratio Filter"
    url: "https://obsproject.com/zh-cn/kb/scaling-aspect-ratio-filter"
  - title: "Render Delay Filter"
    url: "https://obsproject.com/zh-cn/kb/render-delay-filter"
  - title: "OBS Studio · obs-filters · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/zh-CN.ini"
---

# 源缩放与渲染延迟

在像素级效果前缩放源，会改变效果的工作分辨率。渲染延迟则在内存中暂存已渲染的视频帧。

1. 右击源打开`滤镜`，在`效果滤镜`添加`缩放/纵横比`。`分辨率`可填 960x540 等固定尺寸，也可填 16:9 等宽高比。

2. `缩放算法`中，`最近邻插值`保留像素硬边，`双三次插值`较平滑，`Lanczos 插值`较锐利。把 4∶3 直接缩放到 16∶9 会改变比例。

3. 只改一个场景项时，使用源行的`缩放算法`配合变换。源滤镜会影响全部引用。

![画面缩小一半后按 60 fps 缓存三个帧间隔](./assets/diagram.svg)

4. 画面比声音早时，添加`渲染延迟`，按毫秒输入`延迟`（每个滤镜 0–500）。公式为 **1000 × 提前帧数 / 帧率**，60 fps 下提前 3 帧需延迟 50 ms。

5. 把缩放放在延迟前可减少缓冲像素。若声音更早，在`编辑 > 高级音频设置`中给该输入增加正的`同步偏移`。
