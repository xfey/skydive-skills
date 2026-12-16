---
name: tableau-performance-recording
title: "性能记录与事件诊断"
description: "隔离耗时操作，区分数据库查询、布局与渲染开销。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["性能摘要", "时间表", "查询", "优化器"]
sources:
  - title: "Tableau · 记录和分析工作簿性能"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/perf_record_create_desktop.htm"
  - title: "Tableau · 工作簿优化器"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/wbo_overview.htm"
  - title: "Tableau · Tableau 工作簿性能检查表"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/perf_checklist.htm"
---

# 性能记录与事件诊断

性能记录生成包含事件耗时的工作簿，工作簿优化器另行检查元数据。

1. 选择**帮助 → 设置和性能 → 启动性能记录**。执行一次更改筛选器等交互，等待视图绘制完成。

2. 在同一子菜单选**停止性能记录**。打开新工作簿的**性能摘要**，在**时间表**中将长事件对应到受影响的工作表。

![时间表 · 正在执行查询 · 布局](./assets/controls.svg)

3. 选**正在执行查询**事件查看**查询**文本。布局事件耗时长时检查视图结构。在**详细视图**区分经过的时间与 CPU 时间。

4. 通过**服务器 → 运行优化器**查看规则检查结果。每次改动一项，在相似缓存条件下重新记录同一交互进行比较。
