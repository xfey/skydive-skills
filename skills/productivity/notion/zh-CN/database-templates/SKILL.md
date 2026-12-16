---
name: notion-database-templates
title: "数据库默认模板与重复模板"
description: "默认模板决定新建页面的内容，重复模板按时间表直接生成页面。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["数据库模板", "重复", "默认模板"]
sources:
  - title: "数据库模板"
    url: "https://www.notion.com/zh-cn/help/database-templates"
  - title: "自动处理可重复数据库模板"
    url: "https://www.notion.com/zh-cn/help/guides/automate-work-repeating-database-templates"
  - title: "Notion 更新日志 · 2022-08-11 · 进度条、默认模板与 /mermaid"
    url: "https://www.notion.com/zh-cn/releases/2022-08-11"
---

# 数据库默认模板与重复模板

默认模板决定新建页面的内容，重复模板按时间表直接生成页面。

1. 打开新建按钮旁的下拉菜单，选 `添加新页面模板`。为模板命名，填写区块与属性值。

2. 预填关联会让每份副本指向同一页面。若每条记录的关联对象不同，应将其留空。

3. 打开模板旁的 `•••`，将其设为当前视图或全部视图的默认模板。单次使用其他模板时从下拉菜单另选。

![模板 — 正文与属性 · 默认模板 — 当前或全部视图 · 重复 — 周期与起始时间](./assets/diagram.svg)

4. 要定时生成副本，选 `••• → 重复`。按天、周、月或年设置周期，指定间隔、起始日期和时间。

5. 每日重复的模板不能嵌套模板。按周、月、年重复时最多可嵌套三层。关闭重复即可停止生成新副本。
