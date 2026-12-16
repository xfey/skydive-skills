---
name: reaper-parallel-fx
title: "并行效果与输出叠加"
description: "将相邻插件改成并行，控制送往下一级串联效果的合成电平。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["并行效果", "MIDI 合并", "湿声", "增益"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 116"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=116"
  - title: "REAPER Videos · Parallel FX on the Same Track"
    url: "https://www.reaper.fm/videos.php#jep4qzrZIo0"
---

# 并行效果与输出叠加

1. 打开轨道 `FX` 链，依次加入 A、B、C。初始状态下 B 处理 A 的输出，C 处理 B 的输出。

2. 右键点 B，启用 `Run selected FX in parallel with previous FX`。列表中 B 旁会显示并行标记。

3. 此时 A 与 B 接收同一上游信号。共用通道上的输出相加后，进入后面的首个串联效果 C。

![B 与 A 并行](./assets/diagram.svg)

4. 用各分支输出增益平衡电平。两路相同、同相、单位增益的信号相加约增加 6 dB。混入干声可能再次引入共同信号。

5. 若 MIDI 处理器分别输出互补事件，选 `Run selected FX in parallel with previous FX (merge MIDI)`。两路都放行同一音符时可能产生重复事件。

6. 关闭 B 的并行选项恢复串联。每支需要多个处理器时，把各自的串联链放入独立 `Container`，再将容器并行。
