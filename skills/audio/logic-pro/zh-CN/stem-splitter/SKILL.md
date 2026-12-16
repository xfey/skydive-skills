---
name: logic-pro-stem-splitter
title: "大分轨拆分器的分离与自定义子混音"
description: "从一段混合录音中分离可编辑的音频片段，并把其余声部组合成子混音。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["大分轨拆分器", "音轨分离器", "子混音", "总和堆栈"]
sources:
  - title: "Apple · Logic Pro · 通过大分轨拆分器提取人声和乐器大分轨"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp61bae908/mac"
  - title: "Apple · Logic Pro · Logic Pro 13 新功能"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp4a62a494/mac"
---

# 大分轨拆分器的分离与自定义子混音

大分轨拆分器在搭载 M1 或更新芯片的 Mac 上分析单个单声道或立体声音频片段。

1. 在轨道区域按住 Control 点按音频片段，选 `处理 > 大分轨拆分器`。用预置设定初始组合。

2. 勾选要单独提取的声部。Logic Pro 11.2 在人声、鼓、贝斯和其他乐器之外增加了吉他和钢琴。

3. 在支持子混音的版本中，留下至少两项不勾选并开启“子混音”将它们合并。用旁边的更多菜单排除不需要的声部。

![单独提取与合并余下声部](./assets/diagram.svg)

4. 在 Logic Pro 13 中，打开单独架子鼓组件开关，选择所需组件，继续拆分鼓大分轨内的声音。

5. 点按“应用”。Logic 将原片段静音，在下方创建总和堆栈。独奏子轨道可单独编辑，切回原片段前先静音堆栈。
