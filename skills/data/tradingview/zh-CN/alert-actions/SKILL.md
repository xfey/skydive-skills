---
name: tradingview-alert-actions
title: "警报通知、占位符与 Webhook JSON"
description: "配置通知渠道，将替换后的警报字段作为 JSON 正文发送。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["通知", "占位符", "Webhook URL", "JSON"]
sources:
  - title: "TradingView · 如何设置警报"
    url: "https://cn.tradingview.com/support/solutions/43000595315/"
  - title: "TradingView · 如何在警报中使用变量值？"
    url: "https://cn.tradingview.com/support/solutions/43000531021/"
  - title: "TradingView · 如何配置webhook警报"
    url: "https://cn.tradingview.com/support/solutions/43000529348/"
---

# 警报通知、占位符与 Webhook JSON

**创建警报 → 通知**。可分别勾选**应用通知**、**显示弹窗**、**发送电子邮件**或**播放声音**。

- 推送发到已登录的移动应用。桌面弹窗需要通知权限。邮件使用账户地址。

- 在**消息**填写警报名及正文。占位符在触发时替换。JSON 示例为 `{"symbol":"{{ticker}}","close":"{{close}}","interval":"{{interval}}"}`。

![通知 — 应用 · 弹窗 · 邮件 · 消息 — {{ticker}} · {{close}} · Webhook 地址 — POST · JSON](./assets/controls.svg)

- 引号使这三个字段均为字符串。简单价格警报按分钟数据计算，即使图表周期不同，`{{interval}}` 也可能返回 `1`。

- 启用双重身份验证后才可使用 **Webhook URL**。填写接收端 HTTPS 地址，TradingView 通过 HTTP POST 发送消息正文。

- 有效 JSON 使用 `application/json`，其他文本使用 `text/plain`。仅接受 80 和 443 端口，请求超过三秒会被取消。
