---
name: audacity-crossfades
title: "可调渐变与片段、轨道交叉渐变"
description: "设置渐变端点与曲率，连接相邻片段，或混合两轨重叠部分。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["可调整的渐变", "交叉渐变片段", "交叉渐变轨道"]
sources:
  - title: "Audacity Manual · Adjustable Fade"
    url: "https://manual.audacityteam.org/man/adjustable_fade.html"
  - title: "Audacity Manual · Crossfade Clips"
    url: "https://manual.audacityteam.org/man/crossfade_clips.html"
  - title: "Audacity Manual · Crossfade Tracks"
    url: "https://manual.audacityteam.org/man/crossfade_tracks.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 可调渐变与片段、轨道交叉渐变

单段音频只需一条增益曲线。交叉渐变需要接缝两边分别提供淡出与淡入素材。

1. 选出完整渐变时长，打开 `效果器 > 淡入淡出 > 可调整的渐变`。选 `渐变类型`，用 `起点-终点作为` 切换百分比或 dB。

2. `中-淡入淡出调整（%）` 改变曲率并保持端点不动。`便利预置（覆盖控件）` 优先于手动参数。

3. 用 `效果器 > 淡入淡出` 下的 `交叉渐变片段` 时，在**同一轨**两片段接缝两侧选近似等长的音频。端点需在音频内，接缝处隐藏音频会丢失。

![可调整的渐变 单条曲线，交叉渐变片段 同轨衔接，交叉渐变轨道 双轨重叠](./assets/diagram.svg)

4. 用 `交叉渐变轨道` 时先错开两轨使其重叠，再跨两轨选中重叠区。默认上轨淡出、下轨淡入。

5. `静态增益` 用线性斜坡。`静态能量1` 可减轻不相关信号的中点凹陷。相关性强的素材在中间可能叠出更高峰值。
