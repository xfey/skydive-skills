---
name: notion-database-buttons
title: "数据库按钮属性与当前页面变量"
description: "各行共用一套按钮定义，每次点击传入所在行的页面。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["按钮", "当前页面", "编辑自动化", "定义变量"]
sources:
  - title: "数据库按钮"
    url: "https://www.notion.com/zh-cn/help/database-buttons"
  - title: "按钮"
    url: "https://www.notion.com/zh-cn/help/buttons"
  - title: "Make work more efficient with database button properties"
    url: "https://www.notion.com/zh-cn/help/guides/make-work-more-efficient-database-button-property"
---

# 数据库按钮属性与当前页面变量

各行共用一套按钮定义，每次点击传入所在行的页面。

1. 打开 `编辑属性 → 新属性 → 按钮`。设置按钮文字，再选择 `编辑自动化 → 新建操作`。

2. 先添加 `显示确认`。通过 `定义变量` 配合 `@` 或 `∑`，在后续修改前保存当前页面的值。

3. 在 `编辑页面在` 中选择当前页面可修改点击所在行。选定数据库并添加筛选则可批量修改其他记录。

![当前页面 — 点击所在行 · 添加页面到 — 关联至源记录 · 打开页面或 URL — 新建页面](./assets/diagram.svg)

4. 在 `添加页面到` 选择具有关联回源库属性的目标库。给该关联赋值时选当前页面的动态引用，避免选中固定记录。

5. 最后用 `打开页面或 URL` 指向新建页并点击 `保存`。能编辑内容的用户可以运行按钮，修改按钮定义需要数据库编辑权限。
