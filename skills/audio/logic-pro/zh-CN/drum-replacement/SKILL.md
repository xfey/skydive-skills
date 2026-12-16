---
name: logic-pro-drum-replacement
title: "鼓音替换与 MIDI 叠加"
description: "检测鼓声瞬变、选择触发音符并调整新乐器与原录音的时间差。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["鼓音替换", "叠加", "触发音符"]
sources:
  - title: "Apple · Logic Pro · 替换或叠加鼓音"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpc6df7141/mac"
---

# 鼓音替换与 MIDI 叠加

Logic 根据所选音频轨道上的起音创建软件乐器片段。

1. 选择只录到单件鼓的音频轨道，按 **⌃D**（`轨道 > 替换或叠加鼓轨道`）。在“乐器”中选择脚鼓、小军鼓、通鼓或其他。

2. “替换”在完成后静音原轨道上的片段。“叠加”则让原录音与触发的乐器同时发声。

3. 观察触发位置并调整“相对阈值”。提高可排除串音，降低可找回较轻的击打。

![超过阈值的瞬变](./assets/diagram.svg)

4. 选好乐器再设“触发音符”。自动模式使用默认键，手动指定音符可换用其他映射音色并保留检测结果。

5. 循环目标区间并点按“试听”。“时间偏移”负值使起音提前，正值推迟。确认后即可编辑生成的 MIDI。
