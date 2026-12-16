---
name: audition-clip-fades
title: "剪辑增益、局部效果与交叉淡化曲线"
description: "设置局部电平与效果，调整重叠区内成对淡化的形状。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["剪辑增益", "剪辑效果", "交叉淡化", "余弦"]
sources:
  - title: "在 Audition 中匹配、淡化和混合剪辑的音量 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/mixing-multitrack-sessions/clip-volume-matching-fading-mixing.html"
  - title: "在 Adobe Audition CC 中使用包络自动混音 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/mixing-multitrack-sessions/automating-mixes-envelopes1.html"
  - title: "在处理多轨会话时应用效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/applying-effects/applying-effects-multitrack-editor.html"
  - title: "了解如何编辑和排列剪辑 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/mixing-multitrack-sessions/arranging-editing-multitrack-clips.html"
---

# 剪辑增益、局部效果与交叉淡化曲线

重叠决定过渡时长，淡化手柄决定区间内的增益曲线。

1. 选中多轨剪辑，在`窗口 > 属性`用**剪辑增益**统一调整电平。局部变化在黄色音量包络加点。轨道推子仍可独立调节。

2. 要局部加效果，在区间两端拆分，选中间剪辑，在`窗口 > 效果组 > 剪辑效果`插入效果。相邻剪辑保留原有处理。

![剪辑增益 · 固定偏移 · 线性 · 匀速变化 · 余弦 · 两端慢 · 中间快](./assets/diagram.svg)

3. 向内拖上角淡化手柄设时长，上下拖调曲率。同轨重叠两个剪辑即可显示交叉淡化手柄。

4. 右键淡化手柄。**对称**联动两条曲线，**非对称**可让一侧先淡出。重叠只为修剪时可关闭**已启用自动交叉淡化**。

5. 拖动时按住 **⌘**（Ctrl）切换**线性**与**余弦**。余弦两端变化慢，中段较陡。
