---
name: ga4-segment-overlap
title: "细分重叠与独有交集"
description: "解读维恩图，并将交集转为可复用的用户细分。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["细分与受众", "模板库", "细分重叠"]
sources:
  - title: "细分重叠"
    url: "https://support.google.com/analytics/answer/9328055?hl=zh-Hans"
---

# 细分重叠与独有交集

**探索 → 模板库 → 细分重叠**

1. 在**变量**中创建或导入用户细分。向**细分对比**拖入最多三个细分。所有圆共用同一日期范围。

2. 将指针移入独立区域查看**独有**人数。悬停重叠区域查看同时满足条件的用户。三个圆时，中心三重交集单列。

3. 悬停在边界看**非独有**人数。若仅移动设备用户有 60 人，移动设备购买者有 20 人，则移动设备的边界显示 80。

![仅 A → 移动设备 → 60 人 · A ∩ B → 同时满足 → 20 人 · 仅 B → 购买者 → 30 人](./assets/segment-overlap.svg)

4. 在**细分**中放国家/地区，**值**中放指标，查看下方表格。过滤条件对图表和表格同时生效。

5. 右键图中区域或表格单元格，根据所选数据创建细分。检查纳入与排除组后，再应用到其他标签页。
