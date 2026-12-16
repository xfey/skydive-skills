---
name: ga4-landing-page
title: "着陆页与会话来源"
description: "定位入口网址，按渠道评估进入后发生的关键事件。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["标准报告", "互动度", "着陆页"]
sources:
  - title: "着陆页报告"
    url: "https://support.google.com/analytics/answer/12931766?hl=zh-Hans"
  - title: "[GA4]“网页和屏幕”报告"
    url: "https://support.google.com/analytics/answer/12926732?hl=zh-Hans"
---

# 着陆页与会话来源

**报告 → 互动度 → 着陆页**

1. 有网页浏览的会话按首次浏览确定入口。回访用户可在不同会话中计入多个着陆页。

2. 在首列搜索路径。合并仅网址参数不同的行之前先核对查询字符串。

3. 点击着陆页旁的 **+**，搜索并选择**带来会话的来源/媒介**。次级维度会按获取渠道拆分每个入口网址。

![首次浏览 → /guide → 着陆页 · 后续浏览 → /plans → 同一会话 · 结果 → sign_up → 按入口分组](./assets/landing-page.svg)

4. 在**关键事件**中选择目标。后续页面上的注册也会归到本次会话的入口页。要看注册发生位置，用**网页和屏幕**。

5. 出现“未设置”时检查会话是否包含 `page_view`。独立事件也能启动会话，但可能没有可记录的着陆页。
