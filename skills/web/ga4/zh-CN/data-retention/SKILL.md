---
name: ga4-data-retention
title: "延长探索所用的数据保留期"
description: "将符合条件的事件保留期从 2 个月改为 14 个月，区分用户重置与事件到期。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["探索", "数据保留", "延长探索所用的数据保留期"]
sources:
  - title: "数据保留"
    url: "https://support.google.com/analytics/answer/7667196?hl=zh-Hans"
  - title: "“探索”工具使用入门"
    url: "https://support.google.com/analytics/answer/7579450?hl=zh-Hans"
---

# 延长探索所用的数据保留期

**管理 → 数据收集和修改 → 数据保留**

1. 以编辑者身份检查**事件数据**。在标准媒体资源中，趁旧事件尚未到期，将默认的 **2 个月**改成 **14 个月**并**保存**。

2. **探索**依赖保留的事件和用户数据。自由形式表格缺少的早期日期仍可能出现在标准汇总报告中。

3. 延长保留期对尚存数据生效。已删除的月份无法恢复。缩短后，超期记录会在下一次每月删除时被清除。

![默认 → 2 个月 → 事件历史 · 延长后 → 14 个月 → 探索 · 有活动时重置 → 用户标识符 → 更新到期日](./assets/data-retention.svg)

4. 更改在 24 小时后生效。若误缩短期限，可在此期间改回原设置。

5. **有新活动时重置用户数据**会推迟回访用户标识符的到期日。单个事件仍按期失效。大型标准媒体资源可能仅保留两个月。
