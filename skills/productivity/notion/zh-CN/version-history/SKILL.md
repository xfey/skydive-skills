---
name: notion-version-history
title: "版本历史记录与数据库恢复范围"
description: "可以恢复整个快照，也可以仅从旧版复制部分内容。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["版本历史记录", "预览", "恢复"]
sources:
  - title: "删除与恢复内容"
    url: "https://www.notion.com/zh-cn/help/duplicate-delete-and-restore-content"
---

# 版本历史记录与数据库恢复范围

可以恢复整个快照，也可以仅从旧版复制部分内容。

1. 以编辑权限打开 `••• → 版本历史记录`，选择时间点。免费版通常保留 7 天，Plus 版 30 天，商业版 90 天，企业版不限时。

2. 部分恢复时，从预览中复制所需区块到当前页。点击 `恢复` 可将整个历史版本设为当前版本。

3. 需要撤回恢复操作时，重新打开历史记录，选择操作前的版本再次恢复。

![版本历史记录 — 选择时间点 · 预览 — 查看变更 · 恢复 — 设为当前版本](./assets/diagram.svg)

4. 恢复数据库会恢复页面与属性，也可能改变视图。各记录正文需逐页恢复。当前列权限规则仍然有效。

5. 恢复含行内数据库的页面时，可选择是否包含库中页面与属性。已删除页面可另从 `垃圾箱` 恢复。
