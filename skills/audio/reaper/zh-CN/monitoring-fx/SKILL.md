---
name: reaper-monitoring-fx
title: "监听效果与主控渲染路径"
description: "让耳机校正和监听分析独立于导出的主混音。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["监听效果", "主控", "输入效果"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 118"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=118"
  - title: "REAPER Videos · Bypassing Master Buss FX - Reference Mixes"
    url: "https://www.reaper.fm/videos.php#IQcCbj_cOnA"
---

# 监听效果与主控渲染路径

1. 选 `View > Monitoring FX`，或 **⇧ 点按**（**Shift 点按**）主控轨的 `FX` 按钮。添加插件前确认窗口标题。

2. 点 `Add` 加载电平表、校正均衡器或耳机处理器。这条链作用于硬件回放，由各工程标签页共用。

3. 把测量插件放在校正之前可读出未校正信号。移到校正之后则测量实际监听信号。

![处理结果的去向](./assets/diagram.svg)

4. 声卡有多组监听输出时，打开插件引脚连接器，指定需要处理的输出通道对。

5. 按 **?** 在 `Main` 运行 `Monitoring FX: Toggle bypass` 比较整链旁通前后。监听效果仍可能增加回放延迟。

6. 需要写入 `Master mix` 渲染文件的处理，应直接点主控轨 `FX` 添加。常规文件渲染会排除监听效果。
