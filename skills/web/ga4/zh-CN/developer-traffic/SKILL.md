---
name: ga4-developer-traffic
title: "开发者流量与调试排除"
description: "保留调试视图的排错能力，同时从正式报告中排除调试流量。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["数据收集", "创建过滤器", "开发者流量", "debug_mode"]
sources:
  - title: "滤除开发者流量"
    url: "https://support.google.com/analytics/answer/13296662?hl=zh-Hans"
  - title: "监控 DebugView 中的事件"
    url: "https://support.google.com/analytics/answer/7201382?hl=zh-Hans"
---

# 开发者流量与调试排除

**管理 → 数据收集和修改 → 数据过滤器 → 创建过滤器 → 开发者流量**

1. 选**排除**并命名。该过滤器覆盖媒体资源内的调试流量。按 IP 区分的访问由内部流量过滤器处理。

2. 选**测试 → 创建**。用 Tag Assistant 连接一个浏览器，另一个不开预览，在两边触发同名事件。

3. 打开**管理 → 数据显示 → 调试视图**，选择调试设备。先在这里确认收到事件，再看有处理延迟的报告。

![开启调试 → debug_mode → 调试视图 · 测试 → 过滤器名称 → 保留数据 · 启用排除 → 仍可调试 → 报告丢弃事件](./assets/developer-traffic.svg)

4. 留出 24 至 36 小时。在**探索 → 自由形式**中把**测试数据过滤器名称**和**事件名称**放到行，把**事件数**放到值。确认普通访问未被标记。

5. 确认匹配范围后才切换为**已启用**。仍可使用调试视图，但正式数据中被排除的事件永久丢失。改为**未启用**只影响后续流量。
