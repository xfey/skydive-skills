---
name: reaper-pin-connector
title: "多通道轨道与插件引脚"
description: "保留原始立体声，把处理结果写到另一对通道。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["插件引脚", "轨道通道", "并行处理"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 342"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=342"
  - title: "REAPER Videos · The Plugin Pin Connector"
    url: "https://www.reaper.fm/videos.php#NIhFXvkB120"
---

# 多通道轨道与插件引脚

1. 打开轨道的 `Route`，将 `Track channels` 设为 4。这些通道在同一效果链内传递，与硬件输出独立。

2. 选中立体声效果，点 `Param` 旁通常标有 `2 in 2 out` 的输入输出按钮，打开插件引脚连接器。

3. 行代表轨道通道，列代表插件引脚。在输入网格中保留通道 1 接左、2 接右。

![立体声插件输出引脚](./assets/diagram.svg)

4. 在输出网格取消 1/2 的交叉点。左输出接 3，右输出接 4。选 `Pass through unmapped output channels` 保留 1/2。

5. 要继续处理湿声，把下一个插件的输入和输出都接到 3/4。若输入仍在 1/2，插件就会再次收到干声。

6. 用通道混音插件把两对通道汇合到 1/2，或把 3/4 发送到独立返回轨的 1/2。只用立体声父级发送可能听不到湿声。
