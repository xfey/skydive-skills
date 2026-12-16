---
name: audacity-truncate-silence
title: "截去静音与按比例压缩停顿"
description: "将停顿截到固定长度，或在同步轨道中按比例保留超出部分。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["截去静音", "截去检测到的静音", "压缩多余的静音"]
sources:
  - title: "Audacity Manual · Truncate Silence"
    url: "https://manual.audacityteam.org/man/truncate_silence.html"
  - title: "Audacity Manual · Sync-Locked Track Groups"
    url: "https://manual.audacityteam.org/man/sync_locked_track_groups.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 截去静音与按比例压缩停顿

此效果会缩短时间。若只想降低电平并保留时长，可用噪声门。

1. 选择音轨并打开 `效果器 > 特殊 > 截去静音`。在 `检测静音` 下将 `阈值` 设在底噪之上、微弱有效声音之下。

2. `长度` 指连续低于阈值的最短时间。设为 1 秒时，0.7 秒的间隙不受影响。

3. 选 `截去检测到的静音`，用 `截断到` 限制已检出停顿的长度。上限为 0.5 秒时，4 秒停顿缩成 0.5 秒。

![检出停顿 4 秒，固定上限 0.5 秒，超出部分保留一半 1 + 1.5 = 2.5 秒](./assets/diagram.svg)

4. `压缩多余的静音` 只对超过门限时长的部分应用 `压缩到`。检测时长 1 秒、比例 50% 时，4 秒变为 1 + (4 − 1) × 0.5 = 2.5 秒。

5. 关闭 `分别截断轨道` 只删各轨共有的静音。启用后不同轨道的相对时间可能变化。
