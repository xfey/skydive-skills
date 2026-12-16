---
name: audition-zero-crossings
title: "过零点与对齐目标"
description: "让采样剪切点靠近零振幅，并在标记、标尺与帧网格间切换。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["零交叉", "对齐", "时间选择"]
sources:
  - title: "在 Adobe Audition 中选择音频和音频范围 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/selecting-audio.html"
  - title: "使用 Audition 查看、缩放和导航音频 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/workspace-and-setup/viewing-zooming-navigating-audio.html"
  - title: "了解默认键盘快捷键 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# 过零点与对齐目标

在高振幅处剪切易产生突变。让接点两端的电平和斜率接近可减轻爆音。

1. 在**波形**中用**时间选择**工具拖出区间。按 **=** 和 **−** 水平缩放，再拖动边缘微调。

2. 选`编辑 > 零交叉 > 向内调整选择`。两端向内移到过零点，选区随之缩短。

![偏离过零点 · 电平突变 · 向内调整 · 内侧最近过零点 · 对齐到帧 · 视频网格](./assets/diagram.svg)

3. 连续编辑时开启编辑器顶部的**切换对齐**，勾选`编辑 > 对齐 > 对齐到过零`。

4. 定位提示点时选**对齐到标记**。标尺对齐一次只能选一种，**对齐标尺（精准）**随缩放吸附到可见细分刻度。

5. 对画面时改用 SMPTE 时间显示和**对齐到帧**。若帧边界偏离过零点，用短淡化平滑接缝。
