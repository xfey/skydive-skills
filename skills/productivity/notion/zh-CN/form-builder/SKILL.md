---
name: notion-form-builder
title: "表单问题、属性映射与条件逻辑"
description: "每个问题对应数据库属性，每次提交生成一个页面。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["表单", "问题类型", "条件逻辑"]
sources:
  - title: "表单"
    url: "https://www.notion.com/zh-cn/help/forms"
---

# 表单问题、属性映射与条件逻辑

每个问题对应数据库属性，每次提交生成一个页面。

1. 输入 `/form`，或以全部权限在现有数据库点击 `+ → 表单`。选择 `创建 {#} 个问题`，按现有属性生成问题。

2. 点击末题下方的 `+`。在 `••• → 问题类型` 选择文本、`日期` 或 `多选题`，按需开启 `必填` 或 `长答案`。

3. 若需保留原列名，改写问题前关闭 `与属性名称同步`。多选、关联和人员类问题可限制选择数量。

![多选题 — 按答案分支 · 选项 A — 后续问题 A · 选项 B — 后续问题 B](./assets/diagram.svg)

4. Business 或企业版可在多选题上选择 `添加条件逻辑`，让不同答案指向不同后续问题。

5. 在 `表单设置 → 提交屏幕` 定制提交提示，通过 `预览` 查看各分支。已提交记录显示在 `回复` 中。
