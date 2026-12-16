---
name: notion-unique-id
title: "自动编号、ID 前缀与直达链接"
description: "ID 标识页面，不受当前排序和可见行号影响。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["ID", "前缀", "自动编号"]
sources:
  - title: "唯一 ID"
    url: "https://www.notion.com/zh-cn/help/unique-id"
  - title: "数据库属性"
    url: "https://www.notion.com/zh-cn/help/database-properties"
---

# 自动编号、ID 前缀与直达链接

ID 标识页面，不受当前排序和可见行号影响。

1. 点击最右侧的 `+ → ID`。系统为已有页面分配编号，之后每次新建页面都会自动编号。

2. 编号从 1 开始。删除页面会留下空号，筛选、排序都不会重新编号。

3. 打开 ID 列 → `编辑属性 → 前缀`。系统根据团队协作区与数据库名称建议前缀。

![ID — 1 → 2 → 3 · 删除第 2 项 — 1 → 3 · 前缀 — TASK-3](./assets/diagram.svg)

4. 改变前缀会改变显示的标识，数字部分保持不变。需要手动调整序号时可另建数字属性。

5. 带前缀的 `TASK-123` 可通过 `https://notion.so/TASK-123` 打开。前缀为空时无法使用这种短链接。
