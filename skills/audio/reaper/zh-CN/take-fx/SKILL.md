---
name: reaper-take-fx
title: "单个录音版本的效果与包络"
description: "对单个版本加效果，绘制随对象移动的音高或增益修正。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["版本效果", "对象包络", "音高", "静音"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 377"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=377"
  - title: "REAPER Videos · Take Envelopes"
    url: "https://www.reaper.fm/videos.php#hl9X3CVkdLQ"
---

# 单个录音版本的效果与包络

1. 点选要处理的版本，按 **⇧E**（**Shift+E**）打开效果链，点 `Add` 插入插件。该链仅属于此版本，位于轨道效果链之前。

2. 也可从浏览器把效果器直接拖到对象上。在版本效果窗口切换插件复选框，比较旁通前后。

3. 右键点对象，打开 `Take`。启用 `Take volume envelope` 或 `Take pan envelope` 可单独调节电平和声像。

![局部自动化](./assets/diagram.svg)

4. 用 `Take pitch envelope` 按半音调整音高，用 `Take mute envelope` 分段开关声音。拉高轨道可看清各条曲线。

5. 在包络线上 **⇧ 点按**（**Shift 点按**）插点。在修正段两端放锚点，拖动中间的点。右键点节点设置精确值或形状。

6. 移动或复制对象时，版本处理随之移动或复制。切换当前版本后，使用对应版本自己的效果和曲线。
