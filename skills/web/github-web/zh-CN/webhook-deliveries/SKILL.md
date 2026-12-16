---
name: github-web-webhook-deliveries
title: "Webhook 有效负载与重新传递"
description: "核对一次传递的请求和响应，判断是否适合重新传递事件。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["帐户权限", "Webhooks", "Recent deliveries", "Payload", "Redeliver"]
sources:
  - title: "GitHub Docs · 创建网络钩子"
    url: "https://docs.github.com/zh/webhooks/using-webhooks/creating-webhooks"
  - title: "GitHub Docs · 查看 web 挂钩交付"
    url: "https://docs.github.com/zh/webhooks/testing-and-troubleshooting-webhooks/viewing-webhook-deliveries"
  - title: "GitHub Docs · 重新传递 Webhook"
    url: "https://docs.github.com/zh/webhooks/testing-and-troubleshooting-webhooks/redelivering-webhooks"
---

# Webhook 有效负载与重新传递

1. 以管理员身份打开存储库 **Settings → Webhooks**，点 Webhook 网址，打开 **Recent deliveries** 查看过去三天的记录。

2. 新集成用 **Add webhook**，设置 **Payload URL**、**Content type** 与共享 **Secret**，选择事件后点 **Add webhook** 确认。

3. 点传递 GUID，在 **Request** 将 `X-GitHub-Event` 和 `X-GitHub-Delivery` 与接收服务的事件类型和标识符对照。

![Request → 事件与有效负载 · Response → HTTP 状态与正文 · Redeliver → 重新传递原事件](./assets/webhook-deliveries.svg)

4. 查看 **Payload** 中的操作与存储库。**Response** 显示接收端返回的 HTTP 状态、标头与正文。

5. 接收端可能已处理事件但响应超时。重新传递会改变状态的事件前，先核对原操作是否已经生效。

6. 修复接收端后，在原记录点 **Redeliver**，查看新的结果。重新传递会沿用原有效负载与传递 ID。
