---
name: notion-status-and-color
title: "状态分类与条件颜色"
description: "状态标签归属三个固定类别，各视图还可独立设置条件颜色。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["状态", "条件颜色", "页面背景"]
sources:
  - title: "数据库属性"
    url: "https://www.notion.com/zh-cn/help/database-properties"
  - title: "看板视图"
    url: "https://www.notion.com/zh-cn/help/boards"
---

# 状态分类与条件颜色

状态标签归属三个固定类别，各视图还可独立设置条件颜色。

1. 选择 `编辑属性 → 新属性 → 状态`。三个类别为待办事项、进行中、已完成。

2. 打开属性，在各类别下添加或重命名标签。每行只能有一个状态标签，按此属性分组的看板会随标签变化。

3. 在 `视图设置 → 条件颜色 → 新颜色设置` 选择状态属性并指定匹配值。

![待办事项 — 尚未开始 · 进行中 — 正在处理 · 已完成 — 处理完毕](./assets/diagram.svg)

4. 设置 `页面背景` 颜色。表格中的 `应用于` 可限定为匹配单元格，也可以作用于整行。

5. 用 `添加另一个` 追加条件。复制视图会复制颜色规则，其他已有视图仍保留各自设置。
