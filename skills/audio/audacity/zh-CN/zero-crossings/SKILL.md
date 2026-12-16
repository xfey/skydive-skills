---
name: audacity-zero-crossings
title: "编辑边界的过零点"
description: "将光标或选区两端对准低振幅的上行过零点，减轻接缝爆音。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["寻找过零点", "波形", "分离"]
sources:
  - title: "Audacity Manual · Select Menu"
    url: "https://manual.audacityteam.org/man/select_menu.html"
  - title: "Audacity Manual · Audio Clips"
    url: "https://manual.audacityteam.org/man/audacity_tracks_and_clips.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 编辑边界的过零点

接缝两侧采样值突变会产生爆音。让电平和斜率都接近，可减轻突变。

1. 在 `波形` 中放大预定切点。单次拆分用单击，要移走一段则拖选。

2. 剪切前按 **Z** 执行 `选择 > 寻找过零点`。选区两端都可能移动，长度也会相差几个采样点。

3. 观察由负转正的上行过零位置。搜索偏向周围振幅较低处，可能跳过最近的交点。

![振幅突变 落差大，上行过零 寻找过零点 · Z，平滑衔接 斜率相近](./assets/diagram.svg)

4. 立体声的两个声道共用边界。若其中一个仍有突变，可在接缝做短重叠并交叉渐变。

5. 若搜索范围碰到拉伸片段，先选片段并用 `编辑 > 音频片段 > 渲染音调和速度`。调整光标后按 **⌘I**（**Ctrl+I**）拆分。
