---
name: fl-studio-riff-machine
title: "Riff Machine 乐句变换"
description: "分阶段控制音符生成、琶音、镜像、律动与最终音域。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Riff Machine", "琶音", "音域限制"]
sources:
  - title: "Image-Line · Piano Roll Riff Machine"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll_riff.htm"
  - title: "Image-Line · Piano roll Menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll_menu.htm"
---

# Riff Machine 乐句变换

1. 打开【钢琴卷帘（**F7**） > 工具 > Riff Machine】（**⌥E**，**Alt+E**）。按小节设置 Length。选择 Work on existing score 用当前音符作为变换输入。

2. 新建乐句时，在第 1 步选音符进行乐谱，第 2 步选和弦进行预设。Time mul 改变所选模板的持续时间。

3. 第 3 步将和弦分解为单音，Range 控制八度跨度，Gate 控制音长。第 4 步水平镜像倒转时间，垂直镜像翻转音高。

![和弦进行 → 和声来源 · 琶音 → 分解和弦 · 限制音域 → 限定音高](./assets/diagram.svg)

4. 第 5 至 7 步分别改变电平、发音长度与律动。逐一关闭各阶段可试听它们对同一进行的作用。

5. 第 8 步 Fit 限制调性与音域。Throw dice 更换随机种子，Start over 重置所有步骤，Accept 将显示的音符写入钢琴卷帘。
