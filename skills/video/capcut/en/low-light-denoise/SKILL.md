---
name: capcut-low-light-denoise
title: "Video noise reduction and motion detail"
description: "Compare video noise reduction on moving edges and lift dark detail only after choosing a strength."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [Reduce image noise, low light, grain, sharpen, shadows]
sources:
  - title: "How to reduce video noise in CapCut for PC - BASICS · CapCut PC"
    url: "https://www.youtube.com/watch?v=9PwC9_RUEZg"
  - title: "剪映視頻防抖處理‖高清畫質‖視頻降噪的操作技巧‖【剪映教學27】‖鑫創知識庫 · 鑫創知識庫"
    url: "https://www.youtube.com/watch?v=67qx15dLRcE"
---

# Video noise reduction and motion detail

Static shadows expose temporal noise. Moving edges reveal smearing. Compare the same range at full preview quality before and after processing.

1. Isolate a representative section with **Cmd+B** (Windows **Ctrl+B**) at both ends. Temporarily reset `Adjust > Sharpen` to avoid amplifying the noise.

2. Under `Video > Basic`, enable **Reduce image noise** (also labeled **Video noise reduction**). Start with the weaker level and wait for processing.

![Grain, a clean edge and a trailing outline](./assets/comparison.svg)

3. Play at normal speed, then inspect moving edges with **← / →**. Lower the strength if edges leave trails. Apply stronger reduction only to sections that retain detail.

4. Raise **Shadows** a little on the processed clip. If blocky color patches return, lower shadows before adding any sharpening. Judge a short export at full size.

![Shadow noise before and after light reduction](./assets/before-after.png)
