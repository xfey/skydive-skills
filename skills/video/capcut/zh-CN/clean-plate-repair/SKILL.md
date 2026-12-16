---
name: capcut-clean-plate-repair
title: "定格补画与局部蒙版修复"
description: "从固定镜头取干净帧，用羽化蒙版局部修补，前景遮挡处分段处理。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [去杂物, 定格, 空镜补画, 智能消除, 蒙版]
sources:
  - title: "Expert Guide: Seamlessly Remove Objects from Video in Easy Steps"
    url: "https://www.capcut.com/resource/how-to-remove-objects-from-video"
  - title: "How to Remove Objects with AI Remove in CapCut PC | Easy Object Removal (2026 Step by Step Guide) · Claritics"
    url: "https://www.youtube.com/watch?v=jSWsr75p9M0"
  - title: "【剪映教學】輕鬆消除影片不要的東西、AI去除路人、去Logo · 痞凱踏踏 PKstep"
    url: "https://www.youtube.com/watch?v=Ltx5HaSVHpc"
---

# 定格补画与局部蒙版修复

固定机位素材中的干净帧可提供同位置的背景纹理。用蒙版限制修补范围，用片段两端限制持续时间。

1. 在备用副本上找到背景完整的一帧，点时间线上方 **定格**。只将生成的静帧移到待修区间上方，裁齐两端。

2. 保留原片的位置大小。打开 `画面 > 蒙版 > 矩形`，覆盖待修区域及投影，在背景纹理较少处略加羽化。

![用短前景层恢复补丁上方的运动](./assets/tracks.svg)

3. 前景经过补丁时，在经过区间两端选定格按 **Cmd+B**（Windows **Ctrl+B**） 分割。区间上方放同步原片，通过蒙版位置关键帧补回运动前景。

4. 没有干净帧时，支持的版本可用 `画面 > 基础 > 智能消除`。涂抹目标区域和投影后执行消除，逐帧比较纹理是否连续。

![局部修补前后](./assets/before-after.png)
