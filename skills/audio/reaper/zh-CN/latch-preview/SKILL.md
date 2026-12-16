---
name: reaper-latch-preview
title: "锁定预览与选区写入"
description: "联合试听多项参数变化，只把碰过的控件写入选区。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["锁定预览", "时间选区", "自动化"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 366"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=366"
  - title: "REAPER Videos · Ducking with Latch Preview"
    url: "https://www.reaper.fm/videos.php#RTXEE-4a--0"
---

# 锁定预览与选区写入

1. 拖出要写入的时间选区。点击轨道自动化按钮，启用目标包络并让它们进入写入预备。

2. 插件参数可先转动旋钮，再选 `Param > Show track envelope`。检查包络分道的写入预备按钮。

3. 右键点自动化按钮选 `Latch Preview`。播放中只调整需要保持新值的参数。

![写入已调整参数](./assets/diagram.svg)

4. 跨过选区边界试听。临时值保持锁定，原节点仍保留。要放弃预览，在 **?** 的 `Main` 运行 `Automation: Clear all track envelope latches`。

5. 要提交则运行 `Automation: Write current values for actively-writing envelopes to time selection`。每个已调整参数用当前值覆盖整段选区。

6. 名称中含 `all writing envelopes` 的动作范围更广。清除余下锁定，回到 `Read` 试听写入后的衔接。
