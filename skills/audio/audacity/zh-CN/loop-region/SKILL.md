---
name: audacity-loop-region
title: "循环区间与独立选区"
description: "从波形设定循环范围，移动循环边界并保留编辑选区。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["循环播放", "设置所选区为循环", "清除循环区间"]
sources:
  - title: "Audacity Manual · Timeline"
    url: "https://manual.audacityteam.org/man/timeline.html"
  - title: "Audacity Manual · Transport Menu"
    url: "https://manual.audacityteam.org/man/transport_menu.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 循环区间与独立选区

时间标尺的循环区间控制播放。效果仍作用于下方高亮的音频。

1. 在时间标尺上拖出循环区间，按 **空格** 播放。拖端点调整长度，拖中间平移。

2. 要精确定位，先选音频再按 **⇧L**（**Shift+L**）执行 `播录 > 循环播放 > 设置所选区为循环`。

3. 右击标尺，保持 `设置循环区间时在音频中选中` 关闭，就能循环听取短选区的前后文。

![播放区间 2–8 s，编辑选区 4–6 s，联动边界 2–8 s](./assets/diagram.svg)

4. 开启该选项后再拖动标尺调整循环点，波形的高亮范围也随之变化。

5. **L** 切换循环状态并保留边界。`清除循环区间` **⌥⇧L**（**Shift+Alt+L**）移除区间。
