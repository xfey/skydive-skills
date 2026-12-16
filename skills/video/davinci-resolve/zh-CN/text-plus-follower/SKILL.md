---
name: davinci-resolve-text-plus-follower
title: "Text+ 跟随器的字符延迟与动画顺序"
description: "用一组文字关键帧驱动逐字动画，设置固定字符间隔或固定首尾延迟。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["Text+", "跟随器", "修改器", "延迟类型"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 2326–2327"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=2326"
---

# Text+ 跟随器的字符延迟与动画顺序

跟随器错开各字符的同一组动画。空格也计入字符数，会形成额外停顿。

1. 按 **Shift+5** 到 Fusion 页，按 **Shift+Space** 添加 `Text+`，在样式文本框输入文字。右键点击文本框 → `Follower`（跟随器），打开 `检查器 > 修改器 > Follower1`。

2. 在修改器的着色选项卡为不透明度设关键帧，从 **0** 开始，六帧后设为 **1**。关键帧要加在修改器内，跟随器才有可依次执行的变化。

3. 在 `Timing`（时间）中将范围设为全部字符，或在检视器拖选部分字符。顺序可设为从左至右、从内向外或从外向内。

![四个时长六帧的动画依次间隔两帧开始](./assets/diagram.svg)

4. 从左至右时选每个字符之间（Between Each Character），末字延迟为 **(字符数 − 1) × 间隔**。四字间隔两帧依次从 **0、2、4、6** 帧开始。

5. 选首尾字符之间（Between First and Last Character）可在改字数时固定首尾起点跨度。片段末尾还需留足最后一个字符完成动画的时长。
