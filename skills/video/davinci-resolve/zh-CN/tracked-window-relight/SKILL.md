---
name: davinci-resolve-tracked-window-relight
title: "用跟踪窗口为移动的人脸局部补光"
description: "用柔边椭圆跟随人脸，在帧模式下手动修正遮挡造成的漂移。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [窗口, 跟踪器, 局部补光, 关键帧]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 调色师指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 138 · Secondary Windows"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "Darren Mostyn · Power Windows"
    url: "https://www.youtube.com/watch?v=GYQXqrYOVl8"
---

# 用跟踪窗口为移动的人脸局部补光

拍摄逆光人像时，让补光跟着脸移动，保留天空的亮度。先停在动作中间、人脸清楚的一帧。

1. 在 `调色` 页按 **Option+S**（Windows **Alt+S**）。选 `窗口 > 圆形`，拉成覆盖两颊的椭圆。拖动红色柔化手柄，让过渡区跨过下颌。
2. 在 `跟踪器 > 窗口` 中保留 `平移` 和 `竖移`。人物走近镜头时开启 `缩放`，直线运动时关闭 `旋转` 和 `3D`。点击 `正向跟踪与反向跟踪`。

![窗口中心跟随脸颊，柔化范围跨过下颌](./assets/window.svg)

3. 手部遮挡引起漂移时，在跟踪器中从 `片段` 切到 `帧`。在遮挡前最后一帧和恢复后的第一帧各加关键帧。到中间偏离最远处拖回椭圆，必要时在两侧补帧。
4. 在 `一级校色轮` 将 `中灰` 主控轮先提至 **0.03**。播放时按 **Cmd+D**（Windows **Ctrl+D**）对比。下颌出现移动亮边时，加宽柔化范围并减小提亮幅度。

![用前后两个正常帧固定局部修正范围](./assets/repair.svg)
