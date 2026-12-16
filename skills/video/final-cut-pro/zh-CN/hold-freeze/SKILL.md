---
name: final-cut-pro-hold-freeze
title: "静止分段、静帧与倒转播放"
description: "在变速中暂停，或插入可独立修剪的静帧。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["静止", "静帧", "倒转片段"]
sources:
  - title: "Apple · 创建静止分段"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver4c2173c9/mac"
  - title: "Apple · 创建静帧"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verc6b56b42/mac"
  - title: "Apple · 倒转或倒回片段"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver15f879b3/mac"
---

# 静止分段、静帧与倒转播放

静止分段属于运动片段内部，静帧则有自己的时间线边缘。

1. 停在时间线片段的某帧，选“重新定时 > 暂停”（**⇧H**），添加两秒的 0% 静止分段。若已选择范围，则将其首帧静止显示与该范围相同的时长。

2. 拖动重新定时控制柄改变暂停时长。静止结束后继续播放源画面。**⌥⌘R** 会还原所选片段的重新定时。

![同一暂停帧，两种结构，静止分段、静帧、静止图像](./assets/diagram.svg)

3. 在时间线帧上按 **⌥F** 插入独立静帧。若当前使用浏览器源片段，静帧会连接到项目的时间线位置。

4. 选中静帧并按 **⌃D** 精确设定时间长度。可单独给静帧应用变换。

5. 若要连续倒放，选择运动片段并选取“重新定时 > 倒转片段”。重新定时栏的方向随之反转。
