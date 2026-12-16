---
name: ga4-create-event
title: "根据匹配条件创建事件"
description: "筛选特定网页浏览生成新事件，同时保留来源事件。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["事件与字段", "创建事件", "无代码创建"]
sources:
  - title: "教程：设置关键事件"
    url: "https://support.google.com/analytics/answer/12966437?hl=zh-Hans"
  - title: "重命名和生成新事件"
    url: "https://support.google.com/analytics/answer/10085872?hl=zh-Hans"
---

# 根据匹配条件创建事件

**管理 → 数据显示 → 事件 → 创建事件 → 无代码创建**

1. 输入新名称如 `generate_lead`，选择网站数据流，以 `page_view` 为触发事件。先检查代码是否已发送同名事件。

2. 在网址规则中选**包含**并输入 `/thanks`。要精确限定范围，展开匹配设置，将 `event_name 等于 page_view` 与 `page_location` 条件组合。

3. 同一事件须满足全部**匹配条件**。重复访问或刷新也能命中，仅凭确认页无法对潜在客户去重。

![输入 → page_view → 全部网页 · 同时匹配 → page_location → 包含 /thanks · 输出 → page_view → + generate_lead](./assets/create-event.svg)

4. 在详细编辑器中保留默认勾选的**复制源事件中的参数**以保留上下文。在**修改参数**中添加或替换单个参数。

5. 点**创建**。生效后在**报告 → 实时概览**核对两个名称。历史数据保持不变。若只统计符合条件的浏览，将派生事件单独标记为关键事件。
