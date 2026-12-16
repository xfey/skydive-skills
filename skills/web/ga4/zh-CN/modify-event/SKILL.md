---
name: ga4-modify-event
title: "修改事件名、参数与规则顺序"
description: "直接修正传入事件，控制后续规则接收的值。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["事件与字段", "事件", "修改事件"]
sources:
  - title: "重命名和生成新事件"
    url: "https://support.google.com/analytics/answer/10085872?hl=zh-Hans"
---

# 修改事件名、参数与规则顺序

**管理 → 数据显示 → 事件 → 修改事件 → 创建**

1. 按提示选择数据流。填写**修改名称**给规则命名。该名称只用于识别规则。

2. 在**匹配条件**中设置 `event_name` **等于** `pub_article`。只修改部分事件时再加一个参数条件。

3. 在**修改参数**中将 `event_name` 设为 `publish_article`。以后匹配的事件只保留新名称。同步调整依赖原名称的关键事件和受众群体。

![传入 → pub_article → level_name · 修改 → event_name → level_name · 结果 → publish_article → lvl_name](./assets/modify-event.svg)

4. 要改参数名，将 `lvl_name` 设为 `[[level_name]]`，再将原参数的新值留空以移除旧键。保存规则。

5. 用**重新排序 → 应用**调整先后。修改规则依次执行，随后才运行事件创建规则。后续条件需匹配更新后的名称。

6. 修改只作用于后续数据。这里无法改写服务器间通过 Measurement Protocol 发送的事件，也无法匹配 `items` 内的单个字段。
