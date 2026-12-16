---
name: audacity-sample-rates
title: "轨道采样率、重采样与项目采样率"
description: "校正标错的采样率，或在保持音高与时长的同时转换轨道采样点数。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["采样率", "重采样", "项目采样率"]
sources:
  - title: "Audacity Manual · Audio Track Dropdown Menu"
    url: "https://manual.audacityteam.org/man/audio_track_dropdown_menu.html"
  - title: "Audacity Manual · Tracks Menu"
    url: "https://manual.audacityteam.org/man/tracks_menu.html"
  - title: "Audacity Manual · Audio Settings Preferences"
    url: "https://manual.audacityteam.org/man/audio_settings_preferences.html"
  - title: "Audacity Manual · Export Audio"
    url: "https://manual.audacityteam.org/man/file_export_dialog.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 轨道采样率、重采样与项目采样率

时长等于采样点数除以采样率。只改变分母会同时改变速度和音高。

1. 打开轨道三点菜单查看 `采样率`。一秒的 44.1 kHz 单声道片段含 44,100 个采样点。

2. 用 `采样率` 纠正错误标注。按 48 kHz 读取同一批采样仅需 0.91875 秒，音高上升约 1.47 个半音。

3. 实际转换时选择轨道并用 `轨道 > 重采样`。填 48000 得到 48 kHz 轨道。新片段仍为一秒，含 48,000 点，音高不变。

![原始信号 44,100 点 · 1 秒，采样率 · 48 kHz 44,100 点 · 0.919 秒，重采样 · 48 kHz 48,000 点 · 1 秒](./assets/diagram.svg)

4. 在 `音频设置 > 音频设置` 中，`项目采样率` 指定混合不同采样率音轨时的项目采样率。`默认采样率` 用于新项目。

5. 仅需转换交付文件时，在 `文件 > 导出音频` 设 `采样率`。升采样不能找回源信号中缺失的频率。
