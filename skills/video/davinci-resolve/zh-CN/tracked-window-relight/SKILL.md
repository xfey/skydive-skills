---
name: davinci-resolve-tracked-window-relight
title: "窗口柔化与跟踪器的片段、帧模式"
description: "设置窗口柔化，约束跟踪运动类型，并用关键帧局部修正漂移，保持其他帧的位置。"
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

# 窗口柔化与跟踪器的片段、帧模式

**片段** 模式调整整段跟踪路径上的窗口偏移。**帧** 模式可在跟踪结果上逐帧调整局部偏移。

1. 按 **Shift+6** 到 `调色` 页，用 **Option+S**（Windows **Alt+S**）添加节点。选择 `窗口 > 圆形`，拉伸轮廓以覆盖目标，拖红色柔化手柄设置过渡范围。
2. 在 `跟踪器 > 窗口` 中保留 `平移` 和 `竖移`。目标大小变化时开启 `缩放`，直线运动时关闭 `旋转` 和 `3D`。点击 `正向跟踪与反向跟踪`。

![窗口核心范围与外侧柔化边界](./assets/window.svg)

3. 遮挡引起漂移时，在跟踪器中从 `片段` 切到 `帧`。在遮挡前最后一帧和恢复后的第一帧各加关键帧。到中间偏离最远处拖回椭圆，必要时在两侧补帧。
4. 在 `一级校色轮` 将 `中灰` 主控轮先提至 **0.03**。播放时按 **Cmd+D**（Windows **Ctrl+D**）对比。轮廓出现移动亮边时，加宽柔化范围并减小提亮幅度。

![用前后两个正常帧固定局部修正范围](./assets/repair.svg)
