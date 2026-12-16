---
name: audacity-beats-stretch
title: "节拍、小节与可调片段拉伸"
description: "按音乐网格对齐片段长度，并单独调整音高和速度。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["节拍与小节", "音高和速度", "节拍工具栏", "变调"]
sources:
  - title: "Audacity Manual · Timeline"
    url: "https://manual.audacityteam.org/man/timeline.html"
  - title: "Audacity Manual · Time Signature Toolbar"
    url: "https://manual.audacityteam.org/man/time_signature_toolbar.html"
  - title: "Audacity Manual · Audio Clips"
    url: "https://manual.audacityteam.org/man/audacity_tracks_and_clips.html"
  - title: "Audacity Manual · Snapping Toolbar"
    url: "https://manual.audacityteam.org/man/snapping_toolbar.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 节拍、小节与可调片段拉伸

120 BPM、4/4 拍时每拍 0.5 秒，每小节 2 秒。可用拉伸手柄让片段对齐网格。

1. 右击时间标尺选 `节拍与小节`。开启 `视图 > 工具栏 > 节拍工具栏`，设置 `速度` 和 `拍号`。

2. 开启 `吸附` 并选节拍细分。按住 **⌥**（**Alt**）拖动片段上角。直接拖动则是修边。

3. 向外拉会保持音高并减速。速度百分比 = 原时长 ÷ 新时长 × 100%。从 3 秒拉到 4 秒即 75%。

![4/4 · 120 BPM 6 拍 · 3 秒，拉至两小节 8 拍 · 4 秒，仅变调 100 音分 = 1 半音](./assets/diagram.svg)

4. 选择 `编辑 > 音频片段 > 音高和速度`。输入半音与音分，或选中整个片段按 **⌥↑/↓**（**Alt+↑/↓**）逐半音调整。

5. 播放中可改音高，改速度要先停止。应用破坏性效果会渲染拉伸结果，局部处理还可能拆分片段。
