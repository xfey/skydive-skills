---
name: audition-stretch-pitch
title: "伸缩与变调处理及多轨剪辑拉伸"
description: "独立设定时长和音高，或联动两者模拟磁带变速。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["伸缩与变调", "iZotope Radius", "实时", "变频"]
sources:
  - title: "时间与变调操作效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/time-pitch-manipulation-effects.html"
  - title: "使用 Audition 对多轨会话中的剪辑执行伸缩操作 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/mixing-multitrack-sessions/multitrack-clip-stretching.html"
---

# 伸缩与变调处理及多轨剪辑拉伸

伸缩百分比等于新时长除以原时长再乘 100%。设为 125% 时，8 秒变成 10 秒。

1. 在波形中选`效果 > 时间与变调 > 伸缩与变调（处理）`。选 **iZotope Radius**，解除伸缩与变调的锁定，输入**新的持续时间**并将**变调**保持为零。

2. 用半音数指定移调量。要让速度渐变，选 **Audition** 算法并设不同的起止值。点**应用**改写波形。

![源文件 · 8 秒 · 100% · 保持音高 · 10 秒 · 125% · 变频 · 时长增加 → 音高降低](./assets/diagram.svg)

3. 多轨中选`剪辑 > 拉伸 > 启用全局剪辑拉伸`。拖动任一上角白色三角形。多选剪辑可按比例拉伸。

4. 在**属性 > 伸缩**中选**实时**边拖边听，或用**渲染（高品质）**播放已处理的音频。选**关**恢复原长。

5. 单人声选**单音**，混音选**复调**，速度和音高联动选**变频**。复调模式中调高**瞬时灵敏度**可锚定起音。
