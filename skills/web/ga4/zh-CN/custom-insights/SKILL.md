---
name: ga4-custom-insights
title: "自定义数据分析与异常提醒"
description: "按固定阈值或异常变化触发提醒，通知媒体资源用户。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["报告工具", "数据分析", "查看所有数据分析"]
sources:
  - title: "Google Analytics 数据分析"
    url: "https://support.google.com/analytics/answer/9443595?hl=zh-Hans"
---

# 自定义数据分析与异常提醒

**首页 → 数据分析 → 查看所有数据分析 → 创建**

1. 编辑者和管理员可创建自定义数据分析。先查看自动生成的分析数据。建议规则可选**检查并创建**，自行定义条件则选**新建**。

2. 设置**评估频率**。每小时评估仅支持网站数据。应用事件选每天、每周或每月。

3. 选择细分和指标。固定阈值可设置为降幅百分比超过 20%，并核对比较时段。

![评估频率 → 每天 → 网站或应用 · 条件 → 会话数 → 存在异常值 · 送达方式 → 数据分析卡片 → 可选邮件](./assets/custom-insights.svg)

4. 以模型识别异常时选**存在异常值**。系统计算预期范围，无需填写数值阈值。

5. 命名、选择通知接收人后创建。在**查看所有数据分析 → 管理**中调整邮件通知或删除规则。每个媒体资源最多设置 50 个自定义数据分析。
