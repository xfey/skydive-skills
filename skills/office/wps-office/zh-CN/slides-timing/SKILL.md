---
name: wps-office-slides-timing
title: "动画开始方式、延迟与触发器"
description: "安排动画重叠时间，或由指定对象触发一组效果。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 演示", "触发器", "计时", "与上一动画同时", "上一动画之后"]
sources:
  - title: "WPS演示动画计时功能使用指南"
    url: "https://help.wps.cn/c/slides-dhsj/2104502242584940546"
  - title: "Guide to Using Animation Timing Feature in WPS Slides for Mac"
    url: "https://help.wps.com/c/wps-slides-animation-design/2112736169515741186-guide-to-using-animation-timing-feature-in-wps-slides-for-mac"
  - title: "Guide to Using Animation Effects Feature in WPS Slides for Mac"
    url: "https://help.wps.com/c/wps-slides-animation-design/2112737086747111425-guide-to-using-animation-effects-feature-in-wps-slides-for-mac"
---

# 动画开始方式、延迟与触发器

在演示动画窗格中选效果，打开 `动画 > 计时`。**持续时间** 是播放时长，**延迟** 是相对启动事件的等待时间。

1. **单击时** 等下一次点击，**与上一动画同时** 从上一段开始计时，**上一动画之后** 从上一段结束计时。

2. A 持续 2 秒，B 延迟 0.5 秒。选同时启动时 B 在第 0.5 秒开始，选之后启动则在第 2.5 秒开始。

![A · 与上一动画同时 · 上一动画之后](./assets/slides-timing.svg)

3. 展开动画组的 **其他效果选项**，进 **计时 > 触发器**，指定要单击的对象，使它控制该效果。

4. 用 **重复** 设置循环次数。对象触发需在放映中点实际区域，窗格预览只看效果可能发现不了误点。
