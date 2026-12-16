---
name: ableton-live-parallel-rack
title: "音频效果器机架的并行链"
description: "混合干湿两路信号，用链选择器实现交叉淡化。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["音频效果器机架", "并行处理", "链选择器"]
sources:
  - title: "Ableton · Live 12 · 乐器机架、鼓机架与效果器机架"
    url: "https://www.ableton.com/zh-cn/live-manual/12/instrument-drum-and-effect-racks/"
  - title: "Ableton · Live 12 · Live 键盘快捷键"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-keyboard-shortcuts/"
---

# 音频效果器机架的并行链

同一条链中的装置串联处理。音频效果器机架将各条活动并行链的输出相加。

1. 在装置视窗中选中音频效果器，按 **⌘G**（**Ctrl+G**）。展开链列表，右键单击空白处，在处理链之外新建一条空链。

2. 空链直通干声。另一链使用发送型效果时，将 `Dry/Wet` 设为 **100%**，避免再次混入干声。

3. 让两个区域覆盖同一选择器位置。调节链音量分配比例。两份完全相同且同相的信号以单位增益相加约提高 **6 dB**。

![一路输入，分流后混合](./assets/diagram.svg)

4. 需要连续混合时打开 `Chain`，将两区延展至 **0–127**，从相反方向拖动上部淡化手柄覆盖重叠区。

5. 将链选择器映射到宏控制。共用效果器放在机架之后处理混合信号。音频效果器机架没有键盘和力度区域。
