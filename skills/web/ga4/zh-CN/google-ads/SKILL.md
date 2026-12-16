---
name: ga4-google-ads
title: "Google Ads 关联与自动标记"
description: "关联指定 Ads 客户账号，并在重定向时保留广告系列标识。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["广告与关联", "Google Ads 关联", "Google Ads 关联与自动标记"]
sources:
  - title: "将 Google Ads 与 Google Analytics 相关联"
    url: "https://support.google.com/analytics/answer/9379420?hl=zh-Hans"
  - title: "根据 Google Analytics 关键事件创建 Google Ads 转化"
    url: "https://support.google.com/analytics/answer/10632359?hl=zh-Hans"
---

# Google Ads 关联与自动标记

**管理 → 产品关联 → Google Ads 关联 → 关联**

1. 使用同时具有 GA4 编辑者或管理员权限、Google Ads 管理权限的账号。点击**选择 Google Ads 账号**，核对客户 ID。

2. 关联经理账号可能使其下的客户账号都能访问导入数据。选准范围，点**确认 → 下一步**。

3. 分别检查**启用个性化广告功能**和**启用自动标记功能**。前者用于投放受众群体广告，后者附加 `gclid` 等点击标识。

![客户 ID → Google Ads → 确认账号 · 自动标记 → gclid → 重定向时保留 · GA4 → 流量获取 → 带来会话的广告系列](./assets/google-ads.svg)

4. 点**下一步 → 提交**。确保重定向保留查询字符串。最多等待 48 小时再到**报告 → 流量获取 → 流量获取情况**查看 Ads 数据。

5. 用于出价时，根据所需的 Analytics 关键事件创建 Ads 转化。导入前先检查已有转化操作，避免同一结果重复计入。
