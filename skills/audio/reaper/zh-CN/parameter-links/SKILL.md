---
name: reaper-parameter-links
title: "LFO、MIDI 与插件参数链接"
description: "缩放或反转另一控件的变化，跟随 MIDI CC 或同步周期调制。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["参数链接", "LFO", "MIDI 控制器", "缩放"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 395"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=395"
  - title: "REAPER Videos · Parameter Modulation with an LFO"
    url: "https://www.reaper.fm/videos.php#K9OdMf8A92A"
  - title: "Cockos · REAPER User Guide 7.86 · p. 397"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=397"
---

# LFO、MIDI 与插件参数链接

1. 先动目标旋钮。选 `Param > Parameter modulation/MIDI link`，或在 **?** 的 `Main` 运行 `FX: Show parameter modulation/link for last touched FX parameter`。

2. 启用参数调制，用基准滑块设静止值。该旋钮若有生效的包络，包络会接管固定基准值。

3. 启用 `LFO`，选波形并调 `Speed`。用 `Tempo sync` 让周期跟随拍速。`Phase` 移动相位，`Strength` 控制深度。

![控制来源](./assets/diagram.svg)

4. 要跟随另一参数，启用 `Link from MIDI or FX parameter`，打开下方选择器，在同一效果链选源插件和参数。

5. 基准值与 `Offset` 为零时，`Scale` 为 100% 映射整个归一化范围。反向联动可提高基准值并用负缩放。两参数的实际单位可以不同。

6. 使用 MIDI 源时在同一选择器选 `MIDI`，指定总线、通道和 CC。把对应 MIDI 送入轨道，确保事件能传到目标插件。
