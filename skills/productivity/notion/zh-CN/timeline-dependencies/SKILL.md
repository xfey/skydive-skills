---
name: notion-timeline-dependencies
title: "时间轴依赖项与日期自动偏移"
description: "依赖项规定页面之间的先后关系。偏移策略决定前项改期时后项是否跟随。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["时间轴", "依赖项", "日期偏移", "避开周末"]
sources:
  - title: "子项和依赖项"
    url: "https://www.notion.com/zh-cn/help/tasks-and-dependencies"
  - title: "时间轴视图"
    url: "https://www.notion.com/zh-cn/help/timelines"
  - title: "Break tasks into manageable steps with sub-tasks and dependencies"
    url: "https://www.notion.com/zh-cn/help/guides/tasks-manageable-steps-sub-tasks-dependencies"
---

# 时间轴依赖项与日期自动偏移

依赖项规定页面之间的先后关系。偏移策略决定前项改期时后项是否跟随。

1. 打开 `数据库设置 → 更多设置 → 依赖项`，选偏移规则并点击 `启用依赖项`。

2. 在时间轴上悬停于 A，将右侧箭头拖到 B。A 的阻塞对象是 B，B 的前置项是 A。反向连接会改变约束方向。

3. `仅在日期重叠时偏移` 允许间隔缩短，两个区间冲突时才调整后项。

![A 阻塞 B — A 推迟 2 天 · 受 A 阻塞 — B 推迟 2 天 · 间隔不变 — 保持时间间隔](./assets/diagram.svg)

4. `偏移并保持项目间的时间间隔` 会传递日期变动。未作周末调整时，A 推迟两天，B 也推迟两天。

5. `不自动偏移` 保留关联并手动维护日期。自动偏移时可开启 `避开周末`，防止调整后的起止日期落在周末。
