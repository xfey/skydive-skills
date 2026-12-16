---
name: logic-pro-multi-output-instruments
title: "多输出乐器与混音器返回通道"
description: "将插件次级输出接至辅助通道，分别处理、自动化和导出。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["多输出", "辅助通道", "软件乐器"]
sources:
  - title: "Apple · Logic Pro · 使用多输出乐器"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp8e887f45/mac"
  - title: "Apple · Logic Pro · 使用多输出乐器"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp4ff5d47e/mac"
---

# 多输出乐器与混音器返回通道

单个乐器能从同一 MIDI 声部产生多路音频，第一对输出保留在乐器通道条。

1. 点按乐器插槽，选择插件的“多输出”配置。立体声实例只提供主输出对。

2. 在乐器内部混音器或输出分配中，把独立声音送到 3–4、5–6 等输出，主声音保留在 1–2。

3. 按 **X**。在乐器通道条底部每点一次 **+** 增加一路返回。Logic 依次将插件输出分配给新的辅助输入。

![乐器输出对](./assets/diagram.svg)

4. 分别命名辅助通道并插入效果。若返回无信号，检查乐器内部是否已将鼓件或区域分配到该输出。

5. 选择返回通道，选 `选项 > 为所选通道条创建轨道`，即可单独显示自动化轨道并参与轨道导出。
