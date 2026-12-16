---
name: github-web-inbox-filters
title: "收件箱筛选、完成与保存"
description: "区分未读状态与后续订阅，保存自定义通知查询。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["帐户权限", "Notifications", "Inbox", "Done", "Save", "reason:"]
sources:
  - title: "GitHub Docs · 在收件箱中管理通知"
    url: "https://docs.github.com/zh/subscriptions-and-notifications/how-tos/viewing-and-triaging-notifications/managing-notifications-from-your-inbox"
  - title: "GitHub Docs · 收件箱筛选器"
    url: "https://docs.github.com/zh/subscriptions-and-notifications/reference/inbox-filters"
  - title: "GitHub Docs · 键盘快捷方式"
    url: "https://docs.github.com/zh/get-started/accessibility/keyboard-shortcuts"
---

# 收件箱筛选、完成与保存

1. 按 `g n` 打开 **Notifications**。选 **Unread** 或输入 `is:unread`。`reason:review-requested` 可查个人或团队审查请求。

2. 用 `repo:OWNER/REPO reason:mention` 查指定库中直接提及自己的通知。团队提及用 `reason:team-mention`。

3. 点查询旁的 **Save**，命名后选 **Create**。最多支持 15 个自定义筛选器，不支持标题全文检索或否定限定符。

![e · Done → 移出收件箱 · Save → 长期保留 · Shift+M → 取消订阅](./assets/inbox-filters.svg)

4. 聚焦通知后用 **Shift+I** 标为已读，**Shift+U** 标为未读。按 `e` 执行 **Done**，移出收件箱但保留订阅。

5. `is:done` 可查保留三个月的已完成通知。点行内 **Save** 书签可长期保留，用 **Saved** 或 `is:saved` 查找。

6. 按 **Shift+M** 取消该对话的订阅。之后有人直接提及你时可能重新订阅。
