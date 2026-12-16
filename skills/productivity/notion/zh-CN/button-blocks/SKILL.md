---
name: notion-button-blocks
title: "页面按钮、区块插入位置与执行顺序"
description: "页面按钮在所在位置运行一组操作，数据库按钮则以当前记录为上下文。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["按钮", "显示确认", "插入块"]
sources:
  - title: "按钮"
    url: "https://www.notion.com/zh-cn/help/buttons"
  - title: "数据库按钮"
    url: "https://www.notion.com/zh-cn/help/database-buttons"
---

# 页面按钮、区块插入位置与执行顺序

页面按钮在所在位置运行一组操作，数据库按钮则以当前记录为上下文。

1. 输入 `/` 选择 `按钮`。命名并点击 `新建操作`。已有按钮可点击齿轮重新编辑步骤。

2. 把 `显示确认` 放在修改步骤之前，允许使用者在发生变更前取消。

3. 选择 `插入块`，准备内容，再选 `按钮上方`、`按钮下方`、`页面顶部` 或 `页面底部`。

![按钮 — 点击 · 显示确认 — 继续或取消 · 插入块 — 按钮上方或下方](./assets/diagram.svg)

4. 用 `添加另一步骤 → 添加页面到` 新建数据库页面。在 `打开页面或 URL` 中引用上一步新建的页面，即可打开当次结果。

5. 用 `⋮⋮` 排序，先创建对象再引用。点击 `完成`。每次执行插入操作都会生成新副本。
