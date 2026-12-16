---
name: audacity-record-triggers
title: "声控录音与定时录音"
description: "按输入电平、时钟或两者共同限定录制，并安排自动输出。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["声控录音", "定时录音", "设置声音激活电平"]
sources:
  - title: "Audacity Manual · Transport Menu: Transport Options"
    url: "https://manual.audacityteam.org/man/transport_menu_transport_options.html"
  - title: "Audacity Manual · Timer Record"
    url: "https://manual.audacityteam.org/man/timer_record.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 声控录音与定时录音

定时器划定录音时段，电平检测可在时段内暂停录制，因此成品可能短于设定时长。

1. 在 `播录 > 播录选项` 选 `设置声音激活电平`。阈值应高于空闲读数、低于最弱的目标声音。

2. 勾选 `启用声音激活录音`。按 **R** 待录，低于阈值自动暂停。按 **空格** 结束。

3. 要限定时段，先保存修改并只打开一个项目。选 `播录 > 录制 > 定时录音` **⇧T**（**Shift+T**）。

![定时时段 0–10 s，超过阈值 1–3 s + 6–9 s，录入时长 5 s](./assets/diagram.svg)

4. 设 `开始日期和时间`，再填 `结束日期和时间` 或 `长度`。后两项会互相换算。

5. `启用自动保存？` 写入项目，`开启自动导出？` 编码音频。需要连续保留整段时间时关闭声控。
