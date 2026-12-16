---
name: audacity-stereo-channels
title: "立体声拆分、声像与声道配对"
description: "按需拆成左右分置或居中的单轨，再按指定声道顺序组成双轨。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["分离立体声轨", "分离立体声到单声道", "制作立体声轨"]
sources:
  - title: "Audacity Manual · Splitting and Joining Stereo Tracks"
    url: "https://manual.audacityteam.org/man/splitting_and_joining_stereo_tracks.html"
  - title: "Audacity Manual · Tracks Menu: Mix"
    url: "https://manual.audacityteam.org/man/tracks_menu_mix.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 立体声拆分、声像与声道配对

拆分立体声会得到两条可编辑轨道。合并前如何听到这两轨取决于声像位置。

1. 打开轨道面板的三点菜单。`分离立体声轨` 将上轨置于最左，下轨置于最右。

2. `分离立体声到单声道` 将两轨都置中，各自送至左右输出。将一轨静音可单独处理另一来源。

3. 将左声道素材紧挨着放在右声道素材上方。从**上轨**菜单选 `制作立体声轨` 与下一轨配对。

![分离立体声轨 分置左右，分离立体声到单声道 两轨居中，制作立体声轨 上轨 → L · 下轨 → R](./assets/diagram.svg)

4. 配对按 0 dB 处理每路输入，按顺序决定左右。配对前交换两轨顺序即可互换声道。

5. 若要保留音量、声像和包络的作用，选两轨用 `轨道 > 混音 > 混音并渲染`。居中的单声道源可能混成单声道。
