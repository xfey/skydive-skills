---
name: reaper-loudness-normalization
title: "综合响度归一化与真峰值限制"
description: "根据目标响度计算增益，为独立文件或相关分轨设置峰值上限。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["归一化", "综合响度", "真峰值", "砖墙限制"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 416"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=416"
  - title: "REAPER Videos · Post Processing Render"
    url: "https://www.reaper.fm/videos.php#M7QW3CTxWXo"
  - title: "Cockos · REAPER User Guide 7.86 · p. 418"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=418"
---

# 综合响度归一化与真峰值限制

1. 按 **⌥⌘R**（**Ctrl+Alt+R**）打开 `File > Render…`，点 `Postprocess…`。较早的 v7 版本将这些设置放在 `Normalize/Limit/Fade…`。

2. 启用 `Normalize to` 并选 `LUFS-I`。填写交付目标。综合响度依据整个渲染范围计算，改变范围会影响增益。

3. 例如从 −20 LUFS-I 调到 −16 LUFS-I 约需增加 4 dB。原本 −3 dBTP 的峰值在限制前会达到 +1 dBTP。

![示例目标 −16 LUFS-I](./assets/diagram.svg)

4. 启用 `Brickwall limit`，选 `True peak`。按交付要求设上限，例如 −1 dBTP。限制器会在电平调整后压低超限峰值。

5. 独立节目用 `Normalize each file separately`。配套分轨选 `Normalize as if files play together (common gain)`，可在限制前保持相对增益。

6. 查看渲染统计里的最终 LUFS-I 和真峰值。大幅限制可能降低实际响度，有损编码还可能产生额外峰值。
