---
name: cloudflare-d1-console
title: "D1 表浏览与 SQL 控制台"
description: "在已部署的 SQLite 数据库中查看表和限定行数的查询结果。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["D1", "SQLite", "控制台"]
sources:
  - title: "Cloudflare Docs · Getting started"
    url: "https://developers.cloudflare.com/d1/get-started/"
  - title: "Cloudflare Docs · SQL statements"
    url: "https://developers.cloudflare.com/d1/sql-api/sql-statements/"
---

# D1 表浏览与 SQL 控制台

**帐户 → 存储和数据库 → D1 SQL 数据库 → 数据库 → 控制台**

在已部署的 SQLite 数据库中查看表和限定行数的查询结果。

- 选择创建数据库或打开已有库。对照 Worker 绑定核对名称及 ID。控制台直接操作所选云端数据。

- 可用时在“浏览数据”选择表并查看记录。在控制台输入 `SELECT name FROM sqlite_schema WHERE type='table' ORDER BY name;` 并执行。

- 用 `PRAGMA table_info('items');` 查看列和键，将表名换为实际名称。核对类型、可空性及主键列。

![D1 数据库 → sqlite_schema → 表名 → PRAGMA → 列名 → SELECT · LIMIT 25](./assets/diagram.svg)

- 若有 id 列，用 `SELECT id FROM items ORDER BY id LIMIT 25;` 稳定预览一小段数据。分别查看结果行和查询元数据。

- 修改前用相同 WHERE 条件执行 SELECT 预览。已执行的写入不会随 Worker 版本回退。刷新表视图查看已提交的更改。
