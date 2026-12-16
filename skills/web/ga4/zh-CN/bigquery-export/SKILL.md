---
name: ga4-bigquery-export
title: "BigQuery 每天导出与流式导出"
description: "为原始事件选择数据集位置、导出数据流与交付频率。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["广告与关联", "BigQuery 关联", "events_intraday", "流式"]
sources:
  - title: "设置 BigQuery Export"
    url: "https://support.google.com/analytics/answer/9823238?hl=zh-Hans"
  - title: "BigQuery Export 架构"
    url: "https://support.google.com/analytics/answer/7029846?hl=zh-Hans"
---

# BigQuery 每天导出与流式导出

**管理 → 产品关联 → BigQuery 关联 → 关联**

1. 需有 GA4 编辑者权限和所需的 Cloud 项目权限，例如项目所有者。启用 BigQuery API，点**选择一个 BigQuery 项目**，选项目并**确认**。

2. 点**下一步**前核对数据集区域。更换已有导出位置可能需要重新关联并造成数据缺口。用**配置数据流和事件**选择数据流和排除事件。

3. **每天**生成 `events_YYYYMMDD`。标准媒体资源每天批量导出上限为 100 万事件。迟到事件可在三天内更新之前的日表。

![GA4 媒体资源 → 选择数据流 → 排除事件 · 每天 → events_YYYYMMDD → 批量 · 流式 → events_intraday_ → 临时数据](./assets/bigquery-export.svg)

4. **流式**在当天持续写入 `events_intraday_YYYYMMDD`，可能产生额外费用。两种方式可同时选择。日表完成后改用日表，避免重复。

5. 检查并**提交**。在 BigQuery 查看 `analytics_<property_id>`。导出从关联后开始，不自动回填历史。沙盒不支持流式导出。
