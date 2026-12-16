---
name: fl-studio-pre-fader
title: "用 Fruity Send 设置推子前发送"
description: "从指定效果槽取出信号，独立控制干声直通与发送量。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Fruity Send", "推子前", "推子后"]
sources:
  - title: "Image-Line · Mixer Explained"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer.htm"
  - title: "Image-Line · Fruity Send - Effect Plugin"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Fruity%20Send.htm"
---

# 用 Fruity Send 设置推子前发送

1. 在混音器（**F9**）中普通路由箭头从源推子后取音。降低该推子也会降低发送电平。

2. 选中源轨，右键点击目标箭头 >【侧链至此轨道】。此操作开放目标，并保持普通推子后发送量为零。

3. 在源轨第 1 槽加载 Fruity Send 取得未处理输入，或放在最后一个要包含的效果之后。下方效果只处理继续直通的信号。

![推子后 → 效果 → 推子 → 发送 · 推子前 → 独立发送电平 · 干声为零 → 仅发送](./assets/diagram.svg)

4. 右键点击 Send to 选择已连接的轨道。在 Fruity Send 设置 Volume 和 Pan。此时改变源推子不影响该发送电平。

5. 将 Dry 调至 100% 保留原路径。默认零值不会把干声传给下方槽位。多处取音时将前面各个 Dry 旋钮保持全开。
