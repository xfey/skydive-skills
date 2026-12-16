---
name: fl-studio-channel-routing
title: "选择通道与分配混音器轨道"
description: "将所选音源分配到空闲插入轨、同一目标或连续的混音器轨道。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["通道路由", "混音器分配", "插入轨"]
sources:
  - title: "Image-Line · Mixer Explained"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer.htm"
  - title: "Image-Line · Channel Rack & Step Sequencer"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/channelrack.htm"
  - title: "Image-Line · Mixer Menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer_mixermenu.htm"
---

# 选择通道与分配混音器轨道

1. 按 **F6** 打开通道机架，点击通道名称旁的选择灯单选。右键点击其他选择灯追加选择，或沿该列按右键拖选多行。

2. 焦点在机架时，【将所选通道分配至空闲混音器轨道】（**⌘L**，**Ctrl+L**）查找可用插入轨。在通道设置点击 TRACK 可分配单个通道。

3. 要指定目标，按 **F9**，右键点击目标轨道标题，打开【通道路由】。此时快捷键作用于混音器。

![机架焦点 → 空闲插入轨 · 混音器 · ⌘L → 同一插入轨 · 混音器 · ⇧⌘L → 连续插入轨](./assets/diagram.svg)

4. 【将所选通道路由至此轨道】（**⌘L**，**Ctrl+L**）在插入效果之前汇总信号，推子控制合并后的电平。

5. 【从此轨道开始路由所选通道】（**⇧⌘L**，**Ctrl+Shift+L**）按机架顺序分别分配插入轨。目标轨道原有的效果仍参与处理。

6. 查看通道按钮左侧的混音器编号。上下拖动编号可改派未链接的通道。播放列表行号不决定这一分配。
