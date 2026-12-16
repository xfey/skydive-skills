---
name: capcut-karaoke-lyrics
title: "歌词识别与逐字扫色关键帧"
description: "歌词识别确定整句时间，叠加彩色副本，用蒙版关键帧跟随每个字的长短。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [歌词识别, 卡拉OK, 逐字变色, 蒙版, 歌词字幕]
sources:
  - title: "How To Use Auto Lyrics PC CapCut | Quick & Easy · Tutorial Library"
    url: "https://www.youtube.com/watch?v=o71-15yjcaQ"
  - title: "CapCut PC Tutorial: How to Create Lyrics or Karaoke Video | Step-by-Step Guide · Rebecca Sun"
    url: "https://www.youtube.com/watch?v=FoqZbaA5Tn0"
  - title: "剪映电脑版 - 制作卡拉OK效果的几种方法：入场动画/歌词识别/字幕模板 · 桃李芬芳"
    url: "https://www.youtube.com/watch?v=Fb_y_bsf4Is"
---

# 歌词识别与逐字扫色关键帧

歌词识别提供整句时间，第二层文字的蒙版边界决定逐字变色进度。长音处可用相同位置的关键帧暂停扫色。

1. 选歌曲，打开 `文本 > 智能字幕 > 识别歌词`，也可从独立 **字幕** 栏进入。校正歌词，首字对准起唱。用 `文本 > 新建文本` 重排这一句，裁齐时间后隐藏原歌词。

2. 白字做底，向上复制一层，关掉 **应用到全部** 后把副本改黄。两层字体、字间距、位置和时长完全相同。

![蒙版进度百分比在第 8 至 16 帧保持不变](./assets/curve.svg)

3. 右键黄字 **新建复合片段**。用 `画面 > 蒙版 > 线性`，边界转竖直，保留左侧。起点放在第一个字左边。

4. 每唱到一个字就在该字边界给蒙版打点。长音前后设两个相同位置再继续走，羽化收窄，未唱部分仍是清晰白字。
