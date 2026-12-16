---
name: notion-formula-relation-lists
title: "用 filter、map、sum 直接计算关联列表"
description: "即使限制为一页，关联返回的仍是页面列表。Formulas 2.0 可直接读取各页属性。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["Formulas 2.0", "map()", "filter()", "sum()"]
sources:
  - title: "函数简介"
    url: "https://www.notion.com/zh-cn/help/formulas"
  - title: "函数语法和功能"
    url: "https://www.notion.com/zh-cn/help/formula-syntax"
  - title: "关系与汇总"
    url: "https://www.notion.com/zh-cn/help/relations-and-rollups"
---

# 用 filter、map、sum 直接计算关联列表

即使限制为一页，关联返回的仍是页面列表。Formulas 2.0 可直接读取各页属性。

1. 在 `编辑公式` 引用名为 `条目` 的关联，目标库有复选框 `完成` 和数字 `数值`。实际使用时统一替换成对应属性名。

2. `prop("条目").filter(current.prop("完成"))` 保留已勾选的页面。条件里的 `current` 表示当前关联页。

3. `prop("条目").map(current.prop("数值"))` 返回数字列表。若条件还要引用页面的其他属性，应先筛选再映射。

![filter(…) — 保留勾选页 · map(…) — 2、4 · sum() — 6](./assets/diagram.svg)

4. 组合为 `prop("条目").filter(current.prop("完成")).map(current.prop("数值")).sum()`。已勾选的数值 2 和 4 合计为 6。

5. 对筛选后的页面列表用 `.length()` 计数。只取一页时先用 `empty()` 判断空列表，再用 `.first()`。
