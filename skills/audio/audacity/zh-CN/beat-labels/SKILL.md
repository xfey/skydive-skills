---
name: audacity-beat-labels
title: "节拍检测与等间隔标签"
description: "比较瞬态检测标记与按固定数量或间隔生成的编号点标签和区域标签。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["节拍寻找", "常规间隔标签", "标签间隔"]
sources:
  - title: "Audacity Manual · Beat Finder"
    url: "https://manual.audacityteam.org/man/beat_finder.html"
  - title: "Audacity Manual · Regular Interval Labels"
    url: "https://manual.audacityteam.org/man/regular_interval_labels.html"
  - title: "Audacity Manual · Label Tracks"
    url: "https://manual.audacityteam.org/man/label_tracks.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 节拍检测与等间隔标签

节拍检测跟随突出的起音。等间隔标签按时间分段，即使声音偏离网格也保持规律。

1. 只选音频并运行 `分析 > 节拍寻找`。`阈值百分比` 可从默认 65% 起调。调低会检出较弱节拍，调高可减少多余标记。

2. 要精确划分，选 `工具 > 常规间隔标签`。在 `创建标签基于` 选 `标签数量`，按指定数量分布于选区。

3. 选 `标签间隔` 指定固定间距。120 BPM 下每拍 60 ÷ 120 = 0.5 秒。关闭 `调整标签间隔以符合长度` 保持间距。

![节拍寻找 检测峰值，标签间隔 每 0.5 秒，连续区域 长度 = 间隔](./assets/diagram.svg)

4. 将 `标签区域长度（秒）` 设为零生成点。设成与间隔相同可连续分段，设得更短则留空隙。

5. 设置 `标签文本` 和 `开始数字从`。选区含标签轨时结果并入首条选中的标签轨。排除它可另建一组。
