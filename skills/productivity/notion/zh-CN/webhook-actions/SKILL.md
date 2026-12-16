---
name: notion-webhook-actions
title: "Webhook 操作、属性选择与自定义标头"
description: "付费方案可用按钮或数据库自动化向接收网址发送 HTTP POST 请求。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["触发", "发送 Webhook", "接收网址"]
sources:
  - title: "Webhook 操作"
    url: "https://www.notion.com/zh-cn/help/webhook-actions"
  - title: "数据库自动化"
    url: "https://www.notion.com/zh-cn/help/database-automations"
---

# Webhook 操作、属性选择与自定义标头

付费方案可用按钮或数据库自动化向接收网址发送 HTTP POST 请求。

1. 在页面按钮、数据库按钮或数据库自动化中选择 `添加操作 → 发送 Webhook`，粘贴接收网址。

2. 选择 `添加自定义标头`，输入接收方所需的 `键` 和 `值`。请求方式固定为 POST。

3. 数据库自动化可选择发送哪些属性，不能选择按钮属性作为请求内容。页面正文区块不会发送。

![触发 — 点击或事件 · 发送 Webhook — POST 与标头 · 接收网址 — 页面属性](./assets/diagram.svg)

4. 每个自动化最多添加五个 Webhook 操作。Notion 无请求体预览，可在接收端查看实际请求。

5. 企业版所有者可在 `设置 → 连接 → 在自动化中允许 webhook` 控制此功能。
