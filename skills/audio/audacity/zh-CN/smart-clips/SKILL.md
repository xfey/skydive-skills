---
name: audacity-smart-clips
title: "智能片段的修边、移动与剪切线"
description: "恢复隐藏边缘，整体移动多个片段，或重新展开已保存的剪切。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["音频片段", "修剪音频", "打开剪切线"]
sources:
  - title: "Audacity Manual · Audio Clips"
    url: "https://manual.audacityteam.org/man/audacity_tracks_and_clips.html"
  - title: "Audacity Manual · Preferences settings that affect Edit behavior"
    url: "https://manual.audacityteam.org/man/preferences_settings_that_affect_edit_behavior.html"
  - title: "Audacity Manual · Tracks Behaviors Preferences"
    url: "https://manual.audacityteam.org/man/tracks_behaviors_preferences.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 智能片段的修边、移动与剪切线

修边改变播放范围。移动时可见部分和隐藏素材一起平移。

1. 等修边指针出现后向内拖上角。反向拖向空白处可恢复原采样。导出不含隐藏部分。

2. 拖片段顶栏可平移或移入另一轨的空隙。要保持片段位置并换用相邻素材，可先平移，再把两端修回原时间点。

3. 跨多个片段拖选后，拖动**选区内**的顶栏。抓取选区外的顶栏只移动对应片段。

![修边手柄 两端隐藏，移动顶栏 时长不变，整体后移，剪切 单击红线恢复](./assets/diagram.svg)

4. 要恢复内部剪切，在 `首选项`（**⌘,** 或 **Ctrl+P**）打开 `音轨行为 > 打开剪切线`。两端都在片段内部时用 `编辑 > 剪切` **⌘X**（**Ctrl+X**）。

5. 单击红线恢复音频，重开项目后仍有效。右击只移除标记。剪切碰到片段边缘时不留线。
