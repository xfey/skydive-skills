---
name: davinci-resolve-multicam-audio-lock
title: "多机位按声音同步并保持主音轨连续"
description: "按声音同步各机位，保留最佳录音，在不切断混音的情况下更换角度。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [多机位, 角度同步, 实时切换, 音频同步]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 剪辑师指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Editors-Guide.pdf"
  - title: "Blackmagic Design · DaVinci Resolve 20 Editors Guide（英文版）"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Editors-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 42 · Multicam Editing"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# 多机位按声音同步并保持主音轨连续

各机位需录到同一段现场声。若某台相机录入调音台混音，可让该轨贯穿所有切点。

1. 在 `媒体池` 右键点击只含各机位素材的媒体夹 → `使用所选媒体夹新建多机位片段`。`角度同步方式` 选 `音响`，声道选自动，多机位音频保留源音频声道。
2. 掌声造成误匹配时，在各源片段的同一次打板处按 **I**，用 `角度同步方式 > 入点` 重建。将多机位片段剪入时间线。

![不同开机时刻的波形按同一打板峰值对齐](./assets/sync.svg)

3. 在 `剪辑` 页将源片段检视器模式切到 `多机位`。点纯音频按钮，按住 **Option**（Windows **Alt**）点击录入混音的机位，再点最左侧的 `视频` 按钮。
4. 播放时按键盘顶排 **1、2、3** 切换机位。要替换整段画面，把播放头放在段内，按住 **Option**（Windows **Alt**）点击另一格，即可保留原切点。

![画面切换机位，主录音连续播放](./assets/angles.svg)
