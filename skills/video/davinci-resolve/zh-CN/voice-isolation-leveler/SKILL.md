---
name: davinci-resolve-voice-isolation-leveler
title: "人声分离与对白平衡器控制"
description: "在片段或轨道级分离人声与背景声，分别处理过响与过轻的对白。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["人声分离", "对白平衡器", "Fairlight", "对白"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 974–976, 3938–3942"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=974"
---

# 人声分离与对白平衡器控制

**人声分离**（Studio）改变人声与其他声音的比例。**对白平衡器** 随时间调整对白增益。两者均处理已录制素材。

1. 按 **Shift+7** 到 Fairlight 页，选音频片段 → `检查器 > 音频`。整轨统一处理时使用调音台通道的轨道特效控件。避免两级重复处理。

2. 在单声道、立体声或双单声道上开启 `人声分离`（Voice Isolation）。将处理量向 **100%** 提高可增强分离。辅音断裂或环境声突变时减小。

3. 打开 `对白平衡器`（Dialogue Leveler），选择符合录音电平的预设。降低响亮对白压低过响段，提升轻声对白抬高较轻段。

![人声分离改变人声比例，对白平衡分别调整响段与轻段](./assets/diagram.svg)

4. 用 `Background Reduction` 轻度降低背景声。停顿处底噪起伏时先关闭提升轻声对白做比较，再决定是否加强抑制。

5. 用输出增益对齐处理前后的音量再旁路比较。轨道插件可显示处理曲线，片段检查器不显示该曲线。
