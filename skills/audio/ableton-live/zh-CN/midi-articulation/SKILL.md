---
name: ableton-live-midi-articulation
title: "Arpeggiate、Connect 与 Ornament"
description: "把和弦拆成分步音型，在空隙填音，依网格放置装饰音。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["变形工具", "Arpeggiate", "Connect", "Ornament"]
sources:
  - title: "Ableton · Live 12 · MIDI 工具"
    url: "https://www.ableton.com/zh-cn/live-manual/12/midi-tools/"
---

# Arpeggiate、Connect 与 Ornament

选中音符后打开 Clip 视窗的 `Transform` 面板。变形工具会将结果写入 Clip，之后可逐音编辑。

1. 选择 `Arpeggiate`。`Style` 决定顺序，`Steps` 设置移调步数。`Distance` 在启用音阶时使用音级，否则使用半音。

2. 用 `Rate` 设置间隔。`Gate` 低于 **100%** 时音符短于间隔，高于 **100%** 时音符延长。

3. `Connect` 在空隙填音。`Spread` 限定音高变化，`Density` 控制填充密度，`Rate` 决定音长，`Tie` 合并部分相邻音符。

![新起音的位置](./assets/diagram.svg)

4. 在 `Ornament` 中选择 `Flam` 或 `Grace Notes`。Flam 的 `Position` 为负时提前起音，为正时占用原音符开头。**±100%** 对应一个网格单位。

5. 关闭 `Auto` 恢复初始选区，调整后按 **⌘Enter**（**Ctrl+Enter**）应用。重复使用 Ornament 会继续添加音符。
