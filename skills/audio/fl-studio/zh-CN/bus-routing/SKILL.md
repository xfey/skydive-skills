---
name: fl-studio-bus-routing
title: "混音器发送、侧链与子混音"
description: "保留并行发送，替换直达主轨的路径，或仅馈送检测信号。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["子混音", "侧链", "发送", "总线"]
sources:
  - title: "Image-Line · Mixer Explained"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer.htm"
  - title: "Image-Line · Mixer Menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer_mixermenu.htm"
---

# 混音器发送、侧链与子混音

1. 在混音器（**F9**）选中源插入轨。右键点击目标推子下方的路由箭头。连线显示当前源轨发出的路由。

2. 【路由至此轨道】增加可听发送，保留直达主轨的路径。转动目标发送旋钮，控制送入全湿返回轨的电平。

3. 【仅路由至此轨道】经目标轨输出并取消直达主轨的发送。总线应保持连接主轨以便发声。

![普通路由 → 直达与发送并行 · 仅路由 → 总线 → 主轨 · 侧链 → 检测输入](./assets/diagram.svg)

4. 同时选中多个源通道条，右键点击总线轨道头，选择【轨道路由 > 创建子混音】。总线推子与效果处理汇总信号。

5. 【侧链至此轨道】建立可听发送量为零的连接，插件仍可读取源信号。调高发送旋钮会在侧链之外加入可听副本。
