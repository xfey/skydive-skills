---
name: reaper-fixed-lanes
title: "固定分道与多层回放"
description: "将每遍录音保存在独立分道，保留原对象的边界并指定同时发声的分道。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["固定分道", "叠录", "录音"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 169"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=169"
  - title: "REAPER Videos · Recording & Comping & Lanes"
    url: "https://www.reaper.fm/videos.php#5YwwJ4ouvoM"
---

# 固定分道与多层回放

1. 右键点轨道面板，启用 `Fixed item lanes`。每条分道都能放置独立对象，各自设置起止位置和淡变。

2. 在 `Options > Overlapping recording behavior` 选 `Add lanes (new lanes play exclusively)`。每轮录完播放最新分道。

3. 用 `Add lanes in layers (multiple lanes play at once)` 让多层同时播放。若循环录音仍堆在一个对象里，检查 `Loop recording always adds takes`。

![独立的对象边界](./assets/diagram.svg)

4. 把对象拖到末行下方的条纹区即可新建分道。右键点分道按钮可插入、命名分道或更改播放方式。

5. 点分道按钮单听该行。**⌘ 点按**（**Ctrl 点按**）其他按钮可增减播放层。所有发声分道共用轨道效果链。

6. 点分道折叠控件可节省垂直空间。播放哪些分道由分道按钮控制，与显示高度分开设置。
