---
name: notion-offline-pages
title: "Desktop offline pages, database limits and sync"
description: "Offline downloads belong to a device. The desktop and mobile apps support them, while the web browser requires a connection."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Available offline", "First view", "Reconnect"]
sources:
  - title: "Use pages offline"
    url: "https://www.notion.com/help/use-pages-offline"
---

# Desktop offline pages, database limits and sync

Offline downloads belong to a device. The desktop and mobile apps support them, while the web browser requires a connection.

1. On desktop open the page → `••• → Available offline` while connected. Enable it separately on each device.

2. Download required subpages individually. A parent download does not recursively include them.

3. A downloaded database includes the first 50 rows of its first view. Download additional row pages individually for access beyond this range.

![Available offline — This device · First view — First 50 rows · Reconnect — Sync changes](./assets/diagram.svg)

4. Use `Settings → Offline` to find or remove downloads. Paid plans also cache recent pages and favorites unless `Automatic downloads` is off.

5. The `/` menu shows which blocks work offline. Reconnecting syncs edits. Conflicting changes to a single select field can retain only one value.
