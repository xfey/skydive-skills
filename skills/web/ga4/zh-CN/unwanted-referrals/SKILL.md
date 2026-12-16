---
name: ga4-unwanted-referrals
title: "排除支付网关的多余引荐流量"
description: "避免第三方支付跳转回来时覆盖广告系列来源。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["数据收集", "配置代码设置", "列出多余的引荐流量", "ignore_referrer"]
sources:
  - title: "识别多余的引荐流量"
    url: "https://support.google.com/analytics/answer/10327750?hl=zh-Hans"
---

# 排除支付网关的多余引荐流量

**管理 → 数据收集和修改 → 数据流 → 网站 → 选择数据流 → 配置代码设置 → 全部显示 → 列出多余的引荐流量**

1. 在**报告 → 流量获取 → 流量获取情况**中按**带来会话的来源/媒介**检查标为 `referral` 的支付主机，确认实际返回的主机名。

2. 在网站数据流中选择引荐网域匹配方式。单台主机用完全匹配，需覆盖支付子域时使用相应的网域后缀条件。

3. 对已确认的网关如 `paypal.com`、`stripe.com` 分别**添加条件**。各条件按“或”组合，每个数据流最多保存 50 个多余引荐来源。

![流量获取 → email → 原始来源 · 支付主机 → paypal.com → 匹配引荐来源 · 返回页 → ignore_referrer → 保留事件](./assets/unwanted-referrals.svg)

4. 返回时若匹配，代码会设置 `ignore_referrer=true`。事件仍会记录。规则无法补回丢失的广告系列参数，也不能跨站合并访客。

5. 用新访问流程检查。历史行仍保留，回溯期内先前的网关引荐仍可能获得功劳。
