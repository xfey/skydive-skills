---
name: final-cut-pro-white-balance-match
title: "手动白平衡与镜头颜色匹配"
description: "消除偏色或匹配参考帧的整体外观。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["平衡颜色", "匹配颜色", "比较检视器"]
sources:
  - title: "Apple · 手动设定片段的白平衡"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver691a72df7/mac"
  - title: "Apple · 在时间线中匹配片段之间的颜色"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verbbd35b3e/mac"
  - title: "Apple · 比较两个视频帧"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver881dea3ac/mac"
---

# 手动白平衡与镜头颜色匹配

白平衡在目标画面内采样，匹配颜色使用整幅参考图像。

1. 停在有代表性的帧，选取“修改 > 平衡颜色”（**⌥⌘B**）。按 **⌘4** 打开视频检查器。

2. 在“平衡颜色”中选“白平衡”。用滴管点按或拖过曝光正常的中性白区域，避开过曝反光。

![中性采样与整帧匹配，白平衡、匹配颜色、采样点、参考帧](./assets/diagram.svg)

3. 要匹配镜头，选中目标片段并按 **⌥⌘M**。在浏览器或时间线浏览到参考帧并点按采样。

4. 点按“应用匹配项”前可另选参考帧。若某种颜色占据参考帧大部，匹配结果也可能偏向该色。

5. 在视频检查器中开关校正。按 **⌃⌘6** 打开比较检视器，结合 RGB 波形对照画面。
