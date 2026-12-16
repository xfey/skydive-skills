---
name: notion-formula-dates
title: "日期运算、区间端点与文本格式"
description: "日期函数返回不同类型。排期用日期，计算间隔用数字，标签用文本。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["Formulas 2.0", "dateAdd()", "dateBetween()", "formatDate()"]
sources:
  - title: "函数简介"
    url: "https://www.notion.com/zh-cn/help/formulas"
  - title: "函数语法和功能"
    url: "https://www.notion.com/zh-cn/help/formula-syntax"
  - title: "数据库属性"
    url: "https://www.notion.com/zh-cn/help/database-properties"
---

# 日期运算、区间端点与文本格式

日期函数返回不同类型。排期用日期，计算间隔用数字，标签用文本。

1. 在 `编辑公式` 中引用开启 `结束日期` 的日期属性 `区间`。用 `dateStart(prop("区间"))` 和 `dateEnd(prop("区间"))` 读取两端。

2. `dateAdd(dateEnd(prop("区间")), 7, "days")` 返回结束一周后的日期。按自然月计算时用 `"months"`。

3. `dateBetween(dateEnd(prop("区间")), dateStart(prop("区间")), "days")` 按结束减开始计算天数。对调前两项会改变正负号。

![dateAdd() — 日期 · dateBetween() — 整天数 · formatDate() — YYYY-MM-DD](./assets/diagram.svg)

4. 同一天的区间相差零个整天。较短时段用 `"hours"`。纯日期如需首尾两天都计入，可将结果加一。

5. 可选日期标签用 `if(empty(prop("区间")), "", formatDate(dateStart(prop("区间")), "YYYY-MM-DD"))`，结果为文本。
