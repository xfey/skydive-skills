---
name: unreal-engine-insights-trace
title: "捕获Unreal Insights追踪并分析计时器"
description: "录制短时间运行片段，将帧耗时峰值定位到嵌套事件。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["交付", "Unreal Insights", "Trace Store", "Timing Insights"]
sources:
  - title: "Epic Games · 虚幻引擎Trace快速入门指南"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/trace-quick-start-guide-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎5 Unreal Insights参考"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/unreal-insights-reference-in-unreal-engine-5?application_version=5.6"
  - title: "Epic Games · Timing Insights"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/timing-insights-in-unreal-engine?application_version=5.5"
---

# 捕获Unreal Insights追踪并分析计时器

**工具 → Unreal Insights → 运行Unreal Insights**

录制短时间运行片段，将帧耗时峰值定位到嵌套事件。

- 在会话浏览器定位本地追踪存储。在编辑器状态栏打开追踪菜单，选择本地追踪服务器目标和通道。

- 本地服务器运行时点击开始追踪，或在控制台输入 `Trace.Send localhost default,gpu`。用 `Trace.Status` 查看连接与已启用通道。

- 在PIE中运行目标片段。点击**停止追踪**或输入 `Trace.Stop`。在会话浏览器双击会话，或打开已存的.utrace文件。

![通道 / 捕获 · 选区 / 区间 · 计时器 / 自身耗时](./assets/controls.svg)

- 在 **Timing Insights** 的帧面板选择较高的柱。放大区间，展开已记录的游戏线程、渲染线程和GPU轨道。

- 在标尺上拖出时间选区。用**计时器**比较次数、包含时间和独占时间。独占时间高表示子计时器之外的工作较多。
