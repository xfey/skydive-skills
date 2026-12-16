---
name: ga4-key-events
title: "关键事件与统计方法"
description: "标记重要结果，并设定会话中重复触发时的统计方法。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["事件与字段", "事件", "近期事件 / 关键事件", "转化"]
sources:
  - title: "教程：设置关键事件"
    url: "https://support.google.com/analytics/answer/12966437?hl=zh-Hans"
  - title: "更改关键事件的统计方法"
    url: "https://support.google.com/analytics/answer/13366706?hl=zh-Hans"
---

# 关键事件与统计方法

**管理 → 数据显示 → 事件 → 近期事件 / 关键事件**

1. 在**近期事件**中点准确事件名旁的星标。新建时也可开启**标记为关键事件**。早期 GA4 界面称这类事件为转化。

2. 在**关键事件**中打开对应行的 **⋮ → 更改统计方法**。此设置在整个媒体资源内对该事件生效。

3. **每次事件统计一次**会记录每次触发。同一会话内三笔购买计三次关键事件。这是新关键事件的推荐默认方式。

![一次会话 → 提交 3 次 → 事件数    3 · 每次事件统计一次 → 1 + 1 + 1 → 3 次关键事件 · 每次会话统计一次 → 仅首次 → 1 次关键事件](./assets/key-events.svg)

4. **每次会话统计一次**只统计每个会话中该事件首次发生的情况。提交三次计一次关键事件，**事件数**仍为三。

5. **保存**后新统计方式只影响后续数据。在流量获取报告的关键事件列下拉菜单中单选该事件。用于 Google Ads 出价还需要对应的 Ads 转化。
