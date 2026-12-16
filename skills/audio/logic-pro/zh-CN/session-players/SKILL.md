---
name: logic-pro-session-players
title: "伴奏乐手演奏控制与节奏跟随"
description: "控制演奏密度、强弱与时序，指定节奏参考并将演奏转换为 MIDI。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["伴奏乐手", "鼓手", "贝斯手", "键盘手"]
sources:
  - title: "Apple · Logic Pro · 编辑伴奏乐手演奏"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp74b34026/mac"
  - title: "Apple · Logic Pro · 跟随和弦及其他轨道的节奏"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpca8dca3d/mac"
  - title: "Apple · Logic Pro · 将伴奏乐手片段转换为 MIDI 或样式片段"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpcde743bf/mac"
---

# 伴奏乐手演奏控制与节奏跟随

乐手类型决定可用样式。演奏参数属于所选片段，因此相邻片段可使用不同设置。

1. 按 **⌥⌘N** 新建轨道，选“伴奏乐手”，指定乐手与风格。连按生成的片段打开伴奏乐手编辑器。

2. 用“复杂度”控制节奏细节，“强度”控制演奏力度。保持其中一项不变即可独立改变密度或强弱。

3. 贝斯手或键盘手打开“样式”，鼓手打开脚鼓和小军鼓样式。在“跟随以下节奏”中选择参考轨道，或打开“和弦”跟随和弦变化的重音。

![密度与演奏力度](./assets/diagram.svg)

4. “摇摆”推迟交替的八分或十六分音符。在“详细信息”中用“感觉”调整抢拍或拖拍，用“人性化”增加个别音符的时序变化。

5. 需要逐音编辑时按住 **⌥** 拖移拷贝片段，按住 Control 点按副本，选 `转换 > 转换为 MIDI 片段`。原片段保留乐手控制。
