---
name: logic-pro-drum-machine-designer
title: "Drum Machine Designer 鼓垫路由与互斥组"
description: "叠加鼓垫音色、重映射触发音符、截断重叠尾音，按鼓件拆分样式。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["Drum Machine Designer", "鼓垫", "互斥组", "鼓件"]
sources:
  - title: "Apple · Logic Pro · 使用鼓垫控制"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpdcdd1d7a/mac"
  - title: "Apple · Logic Pro · 配合 Drum Machine Designer 使用步进音序器"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp38edb881/mac"
---

# Drum Machine Designer 鼓垫路由与互斥组

主轨道把鼓垫输入音符转换为输出音符。直接演奏子轨道可绕过这一步转换。

1. 在乐器轨道载入 Drum Machine Designer。将采样拖到空鼓垫，选中它，在下方打开 `Q-Sampler Main`。

2. 用鼓垫的 `Input` 菜单指定或学习触发音符。用 `Output` 设置发给子轨道乐器的音符，例如输入 C1、输出 G2。

3. 给两个鼓垫指定同一输入音符即可叠加。展开堆栈，在各子轨道分别设置增益、声像与插入效果。

![同一输入触发两个鼓垫](./assets/diagram.svg)

4. 将开镲与闭镲鼓垫指定到同一个 `Exclusive Group`。任一鼓垫触发时都会截断另一鼓垫的尾音。

5. 按住 Control 点按样式片段，选 `转换 > 按架子鼓组件分离样式片段`。每行都会变成对应子轨道上的单行样式片段。
