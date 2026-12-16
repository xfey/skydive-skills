---
name: ableton-live-remote-mapping
title: "键盘和 MIDI 映射范围"
description: "分配按键、音符与连续控制器，逐项反转参数范围。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["键盘映射模式", "MIDI 映射模式", "映射浏览器"]
sources:
  - title: "Ableton · Live 12 · MIDI 和键盘外部控制"
    url: "https://www.ableton.com/zh-cn/live-manual/12/midi-and-key-remote-control/"
  - title: "Ableton · Live 12 · Live 键盘快捷键"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-keyboard-shortcuts/"
---

# 键盘和 MIDI 映射范围

映射浏览器只列出当前映射模式的分配。一个按键就能让连续参数在两个端点间切换。

1. 按 **⌘K**（**Ctrl+K**）进入键盘映射模式。点击高亮控件，按下目标键，再按同一快捷键退出。

2. 连接硬件时，在【设置 > Link, Tempo & MIDI > MIDI Ports】打开输入端口的【外部控制】。需要设备反馈时也打开输出端口的开关。

3. 按 **⌘M**（**Ctrl+M**），点击目标后转动控制器或弹一个音。映射后的音符专用于外部控制，无法再作为轨道输入。

![控制器输入从左向右增大](./assets/diagram.svg)

4. 在各行设置【最小值】和【最大值】。右键选择【反转】，即可让控制器数值上升时目标值下降。

5. 选中映射后按 **Delete**（**Backspace**）解除绑定。演奏前再次按映射快捷键退出。
