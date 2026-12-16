---
name: notion-formula-editor
title: "公式编辑器、属性引用与局部变量"
description: "Formulas 2.0 逐行计算表达式，保留数字、日期、列表和页面引用等类型。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["Formulas 2.0", "let()", "lets()"]
sources:
  - title: "函数简介"
    url: "https://www.notion.com/zh-cn/help/formulas"
  - title: "函数语法和功能"
    url: "https://www.notion.com/zh-cn/help/formula-syntax"
  - title: "Formulas 2.0：如何在现有设置下使用 Notion 最新升级的函数"
    url: "https://www.notion.com/zh-cn/help/guides/new-formulas-whats-changed"
---

# 公式编辑器、属性引用与局部变量

Formulas 2.0 逐行计算表达式，保留数字、日期、列表和页面引用等类型。

1. 打开滑杆菜单 → `编辑属性 → 新属性 → 公式 → 编辑公式`。从某行打开可实时预览该行结果。

2. 从编辑器选择属性，或用 `prop("N")` 引用名为 N 的数字列。编辑器会把引用显示为属性标记。

3. 查看参数提示或开启 `Show types` 区分列表与单值。只有需要文本结果时才用 `format()`。

![prop("N") — N = 4 · let(x, …) — x = 4 · x * 2 — 8](./assets/diagram.svg)

4. `let(x, prop("N"), x * 2)` 将 N 赋给 x 并在末尾计算两倍值。变量仅在此表达式内生效。

5. `lets(x, prop("N"), y, x * 2, x + y)` 按顺序赋值。N 为 4 时 y 为 8，末尾表达式返回 12。
