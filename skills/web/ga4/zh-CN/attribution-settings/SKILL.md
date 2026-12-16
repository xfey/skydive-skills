---
name: ga4-attribution-settings
title: "报告归因与关键事件回溯期"
description: "设定哪些接触点可获功劳，区分模型追溯与回溯期的生效时间。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["广告与关联", "事件", "归因设置"]
sources:
  - title: "选择归因设置"
    url: "https://support.google.com/analytics/answer/10597962?hl=zh-Hans"
---

# 报告归因与关键事件回溯期

**管理 → 数据显示 → 事件 → 归因设置**

1. 以编辑者身份选择媒体资源。若导航单列该入口，可直接前往**管理 → 数据显示 → 归因设置**。

2. 选择**报告归因模型**。更改会影响以事件级来源、媒介和广告系列维度展示的历史及未来关键事件数据。

3. 首次互动和会话维度沿用各自的归因方式。关联广告转化还应单独核对**可以获得转化功劳的渠道**。

![流量获取 → first_visit · first_open → 7 或 30 天 · 其他关键事件 → purchase → 30、60 或 90 天 · 新回溯期 → 后续事件 → 不追溯](./assets/attribution-settings.svg)

4. 在**关键事件回溯期**下，获取事件 `first_visit` 和 `first_open` 默认 30 天，可改 7 天。其他关键事件默认 90 天，可选 30 或 60 天。

5. 点**保存**。45 天前的接触点在 60 天窗口内有效，在 30 天窗口外无效。窗口更改只对后续数据生效。Google Ads 专用窗口应核对已关联的转化设置。
