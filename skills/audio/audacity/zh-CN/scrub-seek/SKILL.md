---
name: audacity-scrub-seek
title: "用指针跟随播放与定位播放"
description: "连续正反向试听，或跳听短片段来定位转折点。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["跟随播放标尺", "跟随播放", "定位播放"]
sources:
  - title: "Audacity Manual · Scrubbing and Seeking"
    url: "https://manual.audacityteam.org/man/scrubbing_and_seeking.html"
  - title: "Audacity Manual · Transport Menu: Scrubbing"
    url: "https://manual.audacityteam.org/man/transport_menu_scrubbing.html"
  - title: "Audacity Manual · Playback Preferences"
    url: "https://manual.audacityteam.org/man/playback_preferences.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 用指针跟随播放与定位播放

跟随播放改变播放速度，定位播放则跳过部分内容，间隔试听。

1. 选 `播录 > 跟随播放 > 跟随播放`。指针移到起点右侧正放，移到左侧倒放。

2. 播放头未固定时，指针离播放头越远速度越快。靠近播放头可慢听瞬态。

3. 固定播放头时，在 `首选项 > 播放` 关闭 `总是不固定跟随播放`。指针离固定播放头越远，速度越快。

![反向 ← 连续，正向 连续 →，定位播放 跳过间隔](./assets/diagram.svg)

4. 选 `播录 > 跟随播放 > 定位播放` 进行长距离查找。指针越远，两段试听之间跳过的音频越多。

5. 开启 `播录 > 跟随播放 > 跟随播放标尺`。在该区域点击后移动可跟随播放，按住拖动改为定位播放，松开后恢复跟随播放。
