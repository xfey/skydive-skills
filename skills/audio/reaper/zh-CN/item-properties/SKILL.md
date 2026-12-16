---
name: reaper-item-properties
title: "对象边界、内容滑移与播放速率"
description: "保持对象时间线位置不变，独立改变实际播放的源片段。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["对象属性", "源偏移", "滑移", "循环源"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 134"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=134"
  - title: "REAPER Videos · Media Item Properties - Part 1"
    url: "https://www.reaper.fm/videos.php#2h7Z61V3u5w"
---

# 对象边界、内容滑移与播放速率

1. 选中对象按 **F2** 打开 `Media Item Properties`。`Position` 指定左边缘位置，`Length` 设置在工程时间线上的持续长度。

2. 拖边缘修剪。左边缘向右收时，源起点也会后移。普通拖动对象主体则两端一起移动。

3. **⌥ 拖动**（**Alt 拖动**）主体，让音频在固定边界内滑移。向左拖波形或增大 `Start in source` 可从文件更靠后的位置开始。

![边界固定，内容滑移](./assets/diagram.svg)

4. 开启 `Loop source` 后向外拉过源末端会重复源内容。关闭后只能露出已有的源素材。

5. **⌥ 拖动**（**Alt 拖动**）边缘可随边界伸缩内容。`Playback rate` 为 2 时，时间线上每秒读出两秒源素材。

6. 启用 `Preserve pitch when changing rate` 可让变速时音高保持不变。关闭后，速率翻倍会使音高升高八度。
