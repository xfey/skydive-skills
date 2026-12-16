---
name: cloudflare-d1-console
title: "D1 table inspection and SQL Console"
description: "Find tables and preview bounded query results in a deployed SQLite database."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["D1", "SQLite", "Console"]
sources:
  - title: "Cloudflare Docs · Getting started"
    url: "https://developers.cloudflare.com/d1/get-started/"
  - title: "Cloudflare Docs · SQL statements"
    url: "https://developers.cloudflare.com/d1/sql-api/sql-statements/"
---

# D1 table inspection and SQL Console

**Account → Storage & databases → D1 SQL database → Database → Console**

Find tables and preview bounded query results in a deployed SQLite database.

- Select **Create Database** or open an existing database. Compare its name and ID with the Worker binding. The console operates on the selected hosted data.

- Use **Explore Data** where available to select a table and browse rows. In **Console**, run `SELECT name FROM sqlite_schema WHERE type='table' ORDER BY name;` with **Execute**.

- Inspect column names and keys with `PRAGMA table_info('items');`, substituting the chosen table. Review the type, nullability and primary-key columns.

![D1 database → sqlite_schema → Table name → PRAGMA → Column names → SELECT · LIMIT 25](./assets/diagram.svg)

- Preview a stable slice with `SELECT id FROM items ORDER BY id LIMIT 25;` when that column exists. Read result rows and query metadata separately.

- Before an edit, preview the same WHERE condition with SELECT. Executed writes persist independently of Worker version rollbacks. Refresh the table view to see committed changes.
