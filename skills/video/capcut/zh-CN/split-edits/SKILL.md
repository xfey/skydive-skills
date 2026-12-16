---
name: capcut-split-edits
title: "分离音频与 J 型、L 型剪辑"
description: "分离并锁定音频，用修剪手柄错开画面与声音切点，保留片段内部同步。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [J 型剪辑, L 型剪辑, 分离音频, 声画分离, 修剪手柄]
sources:
  - title: "How to Create J and L Cut Sound Transitions in CapCut PC | Step-by-Step Tutorial · Rebecca Sun"
    url: "https://www.youtube.com/watch?v=MUus7vE8o28"
  - title: "How to Make a J-Cut in CapCut for DeskTop · Presentation Zen"
    url: "https://www.youtube.com/watch?v=71TH0lCWZ64"
  - title: "【剪映专业版2023】强大的剪映\"视音频对齐\"功能，极大提高了多机位/分镜拍摄后期制作的效率。同样适用单机位+独立录音的解决方案。 · 老胡油管研究院"
    url: "https://www.youtube.com/watch?v=mCpI5H__k4Y"
---

# 分离音频与 J 型、L 型剪辑

**J 型剪辑** 让后段声音提前进入，**L 型剪辑** 让前段声音延续到下一镜。需要延长的画面一侧应留有源帧。

1. 分别右键两段画面选 **分离音频**。锁住分离出的对白轨，暂时关掉 **主轨磁吸** 和 **联动**。

2. 做 **J 型剪辑**，把 B 画面左边缘右移八帧，再将 A 的右边缘延长到相接处。B 的声音提前八帧进入。

![B 的音频先于画面开始，晚于画面结束](./assets/tracks.svg)

3. 做 **L 型剪辑**，将前段画面尾部收短六帧，后段画面向左延长六帧。前段声音在画面切换后保留六帧。

4. 只拖片段边缘，整段挪动画面会错口型。接缝有爆音时，在停顿处给分离音频加短淡入淡出。
