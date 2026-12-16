---
name: ableton-live-freeze-bounce
title: "轨道冻结、应用冻结与就地渲染"
description: "可逆地降低 CPU 负载，或按 Live 12 版本选择命令，把装置处理固化为音频。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["冻结轨道", "应用冻结", "就地渲染轨道"]
sources:
  - title: "Ableton · Live 12 · 计算机音频资源与策略"
    url: "https://www.ableton.com/zh-cn/live-manual/12/computer-audio-resources-and-strategies/#track-freeze"
  - title: "Ableton · Live 12 · 渲染为音频"
    url: "https://www.ableton.com/zh-cn/live-manual/12/bounce-to-audio/"
  - title: "Ableton · Live 12 · Live 键盘快捷键"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-keyboard-shortcuts/"
  - title: "Ableton · Live 12.2 版本说明"
    url: "https://www.ableton.com/en/release-notes/live-12/#live-122"
---

# 轨道冻结、应用冻结与就地渲染

冻结缓存 Clip 播放结果。就地渲染会替换轨道。Session 和 Arrangement 共用同一轨道。

1. 在含 Clip 的轨道选择【编辑 > 冻结轨道】，或按 **⇧⌥⌘F**（**Ctrl+Alt+Shift+F**）。编组、返送和总轨道不能冻结。

2. 仍可调节混音器音量、声像和发送。用【解冻轨道】恢复装置编辑。改变侧链触发源后需解冻接收轨并重新冻结，缓存不会跟随新输入。

3. 冻结的 Session 循环只包含两轮，更长的未链接包络可能改变效果。通过 External Instrument 或 External Audio Effect 接入硬件时需实时冻结。

![渲染后还能编辑什么](./assets/diagram.svg)

4. **12.0–12.1** 右键选择【冻结并应用冻结】，已冻结轨道选【应用冻结】。**12.2** 起改用【就地渲染轨道】。替换后的音频不能通过解冻还原。

5. 选择【渲染到新轨道】或按 **⌘B**（**Ctrl+B**）保留原轨并静音已渲染部分。渲染包含混音器之前的装置处理，推子与发送仍可调节。
