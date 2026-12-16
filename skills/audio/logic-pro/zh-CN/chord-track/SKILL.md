---
name: logic-pro-chord-track
title: "和弦轨道输入与片段和弦覆盖"
description: "输入和弦网格，并为各伴奏乐手片段分别选择全局或片段和弦。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["和弦轨道", "片段和弦", "音高源"]
sources:
  - title: "Apple · Logic Pro · 添加和删除和弦"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpae2172e3/mac"
  - title: "Apple · Logic Pro · 选取伴奏乐手片段跟随的和弦"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp87927044/mac"
  - title: "Apple · Logic Pro · 编辑和弦"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp5bdc8ead/mac"
---

# 和弦轨道输入与片段和弦覆盖

全局和弦轨道可以驱动多个乐手。片段和弦随单个演奏片段移动，允许局部使用不同和声。

1. 选 `轨道 > 全局轨道 > 显示和弦轨道`。将播放头放在第一处和弦变化位置，点按和弦轨道头的 **+**。

2. 连按和弦打开“编辑和弦”。选择根音、性质、扩展音与低音。指定不同低音可形成斜线和弦。

3. 按 **Tab** 按吸附单位前进。智能吸附下每次前进一小节。不输入新和弦会延长原和弦。

![两种和声来源](./assets/diagram.svg)

4. 选中有音高的伴奏乐手片段，在 `片段检查器 > 音高源` 选“和弦轨道”。修改全局和弦会改变该片段的和声。

5. 要局部变化，在伴奏乐手编辑器中用铅笔添加和弦。将“音高源”改为“片段和弦”，其他乐手的和声不受影响。
