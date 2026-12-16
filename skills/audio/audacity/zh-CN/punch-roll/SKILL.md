---
name: audacity-punch-roll
title: "插卷录制的接入点与预卷"
description: "回听接入点前的音频，重录后半段，用短交叉渐变平滑衔接。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["插卷录制", "预卷", "交叉渐变"]
sources:
  - title: "Audacity Manual · Punch and Roll Record"
    url: "https://manual.audacityteam.org/man/punch_and_roll_record.html"
  - title: "Audacity Manual · Recording Preferences"
    url: "https://manual.audacityteam.org/man/recording_preferences.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 插卷录制的接入点与预卷

插卷录制从光标起替换后续内容。选区终点不会自动结束重录。

1. 在 `Audacity > 首选项 > 录音`（Windows/Linux 为 `编辑 > 首选项 > 录音`）找到 `插卷录制`。

2. `预卷` 决定回听时长，默认 5 秒。`交叉渐变` 决定接缝混合时长，默认 10 毫秒。

3. 按 **空格** 停止。在要替换的内容前选一个安静位置单击。用耳机避免回听串入输入端。

![预卷 5 秒，交叉渐变 10 ms，新录音 持续至停止](./assets/diagram.svg)

4. 按 **⇧D**（**Shift+D**）执行 `播录 > 录制 > 插卷录制`。跟随回听节奏，在光标处接入。

5. 按 **空格** 结束新录音。如果接入总是偏晚，先校准录音延迟再调整渐变长度。
