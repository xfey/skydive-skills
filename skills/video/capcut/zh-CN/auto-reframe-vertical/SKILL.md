---
name: capcut-auto-reframe-vertical
title: "智能裁剪与横屏转竖屏关键帧跟随"
description: "将 16:9 转成 9:16，用位置关键帧修正跟随漂移，裁切损失过多时改用背景填充。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [智能裁剪, 横屏转竖屏, 位置关键帧, 主体跟随, 背景填充]
sources:
  - title: "CapCut Auto Reframe: Resize & Optimize Video Content"
    url: "https://www.capcut.com/tools/auto-reframe"
  - title: "How to Use Auto Reframe in CapCut PC Pro in 2026 · The Question Station"
    url: "https://www.youtube.com/watch?v=N9WSu5Ef7XI"
  - title: "我如何用剪映智能裁剪，3秒完成横竖屏转换？ · AI Toolbox"
    url: "https://www.youtube.com/watch?v=pzd9-5MP0BM"
  - title: "How to Blur Background in CapCut Like an Expert | Easy Guide"
    url: "https://www.capcut.com/resource/how-to-blur-background-in-capcut"
---

# 智能裁剪与横屏转竖屏关键帧跟随

等高裁切时，9:16 只保留 16:9 原片约 **32%** 的宽度。跟随目标改变处先分段，便于分别调整。

1. 从首页打开 **智能裁剪**，导入横屏素材，选 **9:16**。降低 **位移速度** 可平缓移动，提高则有助于减少跟随滞后。生成新草稿后按 **Cmd+B**（Windows **Ctrl+B**） 分段细调。

2. 播放器 **比例** 设为 **9:16**。跟随偏移处关闭该段自动裁剪，或换回对应区间的横屏原片。

![移动竖屏裁切框与保留原片全宽的对照](./assets/comparison.svg)

3. 在 `画面 > 基础 > 位置大小` 放大至竖向铺满。运动起止处给 **位置** 打点，转向处补调 X，让目标留在竖屏范围内。

4. 需要完整保留横向内容时，将画面缩至等宽，主轨选 `画面 > 基础 > 背景填充 > 模糊` 铺底。最后重新定位文字。

![横屏原片和竖屏取景](./assets/before-after.png)
