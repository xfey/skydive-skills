---
name: notion-database-access
title: "数据库页面规则与属性访问权限"
description: "商业版与企业版可用页面规则授予记录访问权限，再用属性规则限制具体列。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["页面级访问权限", "属性访问权限", "预览"]
sources:
  - title: "共享和权限设置"
    url: "https://www.notion.com/zh-cn/help/sharing-and-permissions"
  - title: "管理数据库属性访问权限"
    url: "https://www.notion.com/zh-cn/help/database-property-access"
---

# 数据库页面规则与属性访问权限

商业版与企业版可用页面规则授予记录访问权限，再用属性规则限制具体列。

1. 以全部权限打开源数据库 → `共享 → 页面级访问权限 → 添加新规则`。有多个数据源时先选择来源。

2. 选择人员或创建者属性，设置权限级别并点击 `创建规则`。匹配的人员获得相应页面的权限，原有更高的数据库权限仍生效。

3. 只有单行权限的人可从通知或共享的链接视图打开匹配页面。此规则本身不提供全库新建权限。

![页面级访问权限 — 可打开的记录 · 属性访问权限 — 可见字段 · 预览 — 实际权限](./assets/diagram.svg)

4. 在原始表格中打开列标题 → `属性访问权限`。选择 `继承自数据库`、`仅允许编辑值` 或其他默认值。最多配置 20 个属性。

5. 为个人或群组添加例外，通过 `预览` 查看指定人员的权限。列规则无法开放无权访问的行。在视图中隐藏列只会改变显示。
