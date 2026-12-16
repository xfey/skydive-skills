---
name: reaper-dynamic-split
title: "按瞬态或门限动态分割"
description: "预览切点、保留起音，只移除持续低于门限的区间。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["动态分割", "瞬态", "噪声门", "迟滞"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 150"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=150"
  - title: "Cockos · REAPER User Guide 7.86 · p. 189"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=189"
---

# 按瞬态或门限动态分割

1. 右键点所选音频，选 `Item processing > Dynamic split items…`。竖线预览切点，暗色区表示将移除的内容。

2. 按起音切片时选 `At transients`。调瞬态灵敏度和阈值，直到预览线分开目标起音。增大 `Min slice length` 可减少密集切点。

3. 去静音时关闭瞬态检测，同时勾选 `When gate opens` 和 `When gate closes`。把 `Threshold` 设在底噪之上、需要保留的弱音之下。

![按门限切片](./assets/diagram.svg)

4. 负值 `Hysteresis` 让关门电平低于开门电平。增大 `Min silence length` 可保留短暂停顿。

5. 给首尾留出余量，保住起音与尾音。确认暗色区确实要去掉时再开启 `Remove silent areas`。

6. 要独立对象就选分割操作。需要连续对象来校正节奏则选 `Add stretch markers`。执行所选操作应用预览结果。
