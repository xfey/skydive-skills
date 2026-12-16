---
name: ga4-attribution-models
title: "归因模型与最终点击对比"
description: "对同一结果比较按比例分配的功劳与付费和自然渠道最终点击归因。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["广告与关联", "归因", "模型对比", "以数据为依据的归因"]
sources:
  - title: "模型对比报告"
    url: "https://support.google.com/analytics/answer/10596865?hl=zh-Hans"
  - title: "归因工具使用入门"
    url: "https://support.google.com/analytics/answer/10596866?hl=zh-Hans"
---

# 归因模型与最终点击对比

**广告 → 归因 → 模型对比**

1. 若按关键事件分组，打开**关键事件归因模型**。旧版显示**模型对比**。选定一个关键事件和日期范围。

2. 两列共用同一渠道、来源或广告系列维度。按需添加设备过滤条件并保持报告时间口径一致。

3. 在一列模型下拉菜单选**以数据为依据的归因**（数据驱动）。模型依据路径数据分配功劳，一个渠道可只获得一次关键事件的部分功劳。

![路径 → 搜索 → 邮件 → 随后直接访问 · 数据驱动 → 模型估算 → 可分摊功劳 · 最终点击 → 邮件 → 全部功劳](./assets/attribution-models.svg)

4. 另一列选**付费渠道和自然渠道 - 最终点击**。最后一个符合条件的非直接渠道获得全部功劳。全程均为直接流量时归给直接流量。

5. 逐行比较关键事件和收入的归因差异。这里的比较不会修改媒体资源报告模型。线性和根据位置等已停用的模型无法再选。
