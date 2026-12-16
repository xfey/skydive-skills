---
name: reaper-dry-run
title: "渲染试算与响度统计"
description: "不写出音频文件，直接查看综合响度、短时峰值与响度范围。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["渲染试算", "综合响度", "真峰值", "响度范围"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 418"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=418"
  - title: "REAPER Videos · Dry Render Run"
    url: "https://www.reaper.fm/videos.php#A1xYDfY_vdQ"
---

# 渲染试算与响度统计

1. 按 **⌥⌘R**（**Ctrl+Alt+R**）打开 `File > Render…`。设定实际来源、范围、通道和尾长。测原混音时关闭归一化和限制。

2. 点 `Dry run (no output)`。渲染窗口处理信号并收集统计数据，不生成目标音频文件。

3. 多路输出时在图下选择文件或轨道。将鼠标悬停在图上，查看对应时间点的峰值和响度。

![响度测量窗口](./assets/diagram.svg)

4. `LUFS-I` 表示带门控的综合响度，`LRA` 表示响度范围。`LUFS-M` 的窗口为 400 毫秒，`LUFS-S` 为三秒，两者最大值可能相差很大。

5. 选择真峰值统计可计入估算的采样间峰值。采样峰值低于 0 dBFS 时，真峰值仍可能超过 0 dBTP。

6. 用 `Export HTML stats` 保存结果。按 **?** 在 `Main` 运行 `File: Dry run render project, using the most recent render settings` 可按上次设置重测。
