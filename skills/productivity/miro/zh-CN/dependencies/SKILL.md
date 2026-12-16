---
name: miro-dependencies
title: "表格与时间线中的阻塞依赖"
description: "在两种视图中追踪前置和后续记录，并区分依赖关系与实际排期。"
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["任务依赖", "受前项阻塞", "阻塞后项", "时间线依赖"]
sources:
  - title: "Tables"
    url: "https://help.miro.com/hc/en-us/articles/22760922335506-Tables"
  - title: "Timeline"
    url: "https://help.miro.com/hc/en-us/articles/20185235301650-Timeline"
---

# 表格与时间线中的阻塞依赖

在两种视图中追踪前置和后续记录，并区分依赖关系与实际排期。

1. 在商务版或企业版表格最右侧点 `+` → `Blocked by` 或 `Blocking`，命名关系字段并点 `Create`。

2. 若 A 完成后才能做 B，在 B 的 `Blocked by` 单元格选 A。反向读法是 A 的 `Blocking` 中有 B。前置和后续均可多选。

3. 在单元格下拉菜单选记录，点击外部保存。在时间线上悬停条形，从连接点拖到另一个条形即可画依赖线。

![受前项阻塞 · 阻塞后项 · 时间线依赖](./assets/diagram.svg)

4. 关联字段会跨视图创建。若只在时间线看到连线，点表格的 `Hide fields`（眼睛图标），取消勾选 `Blocked by`。

5. 移动前置任务不会自动改动后续日期，需手动调整后续条形。此原生关系不适用于 Jira 同步记录及其他第三方记录。
