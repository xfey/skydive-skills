---
name: ga4-search-console
title: "关联 Search Console 并发布报告"
description: "将已验证网站与一个网站数据流配对，显示查询及着陆页报告。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["广告与关联", "Search Console 关联", "关联 Search Console 并发布报告"]
sources:
  - title: "将 Search Console 与 Google Analytics 相关联"
    url: "https://support.google.com/analytics/answer/10737381?hl=zh-Hans"
  - title: "自定义报告导航栏"
    url: "https://support.google.com/analytics/answer/10460557?hl=zh-Hans"
---

# 关联 Search Console 并发布报告

**管理 → 产品关联 → Search Console 关联 → 关联**

1. 需要 GA4 编辑者权限及 Search Console 媒体资源的经验证所有权。点**选择账号**，选对应网站并**确认 → 下一步**。

2. 选择该网站的网站数据流。双方只能一对一关联，每个 GA4 媒体资源只能有一个此类关联数据流。检查并提交。

3. 打开**报告 → 库**，在 **Search Console** 集合点 **⋮ → 发布**。若没有该卡片，用 Search Console 模板创建集合，保存后发布。

![已验证网站 → Search Console → 所有者 · 网站 → 单个网站数据流 → 关联 · 库 → 发布集合 → 查询与网页](./assets/search-console.svg)

4. 打开 **Google 自然搜索查询** 查看搜索字词、展示、点击和排名。通过 **Google 自然搜索流量**按着陆页对照 Analytics 互动指标。

5. 数据约有 48 小时延迟，最多显示 16 个月。可用历史从网站验证与数据流创建两者中较晚的时间开始。
