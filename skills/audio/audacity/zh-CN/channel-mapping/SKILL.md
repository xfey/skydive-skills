---
name: audacity-channel-mapping
title: "多声道导出的自定义映射"
description: "将项目轨道接入指定输出声道，复制一路信号或把多轨合入同一声道。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["自定义映射", "声道", "导出音频"]
sources:
  - title: "Audacity Manual · Advanced Mixing Options"
    url: "https://manual.audacityteam.org/man/advanced_mixing_options.html"
  - title: "Audacity Manual · Export Audio"
    url: "https://manual.audacityteam.org/man/file_export_dialog.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 多声道导出的自定义映射

自定义映射规定单个文件内的声道编号。多文件导出会产生多个独立文件。

1. 打开 `文件 > 导出音频` **⌘⇧E**（**Ctrl+Shift+E**）。选 WAV 等支持多声道的格式，再选 `声道 > 自定义映射`。

2. 点 `配置`。左列是源轨，右列是编号输出声道。用滑块在格式上限内设置输出声道数。

3. 依次点源端和目标端建立连线。单击连线可移除。立体声源会分别列出两个声道。

![直连 A → 1 · B → 2，复制 A → 1 + 2，求和 A + B → 1](./assets/diagram.svg)

4. 把一路接到多个目标可复制信号。把两路接到同一目标会求和，需为合成峰值留余量。

5. 按接收方的声道规范排列连线。Audacity 分配输出编号，具体扬声器位置由播放系统解释。
