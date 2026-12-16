---
name: ga4-attribution-paths
title: "关键事件归因路径与接触点"
description: "区分发起、辅助和完成关键事件路径的渠道。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["广告与关联", "关键事件", "关键事件归因路径"]
sources:
  - title: "“关键事件归因路径”报告"
    url: "https://support.google.com/analytics/answer/10595568?hl=zh-Hans"
  - title: "开始投放广告"
    url: "https://support.google.com/analytics/answer/10607798?hl=zh-Hans"
---

# 关键事件归因路径与接触点

**广告 → 关键事件 → 关键事件归因路径**

1. 广告报告需要关联广告产品。归因版导航中打开**归因 → 归因路径**。在图表上方选择关键事件和日期范围。

2. 将主维度从渠道组改为来源、媒介或广告系列。用路径长度控件限定至少两个接触点，聚焦辅助路径。

3. 查看早期、中期和后期接触点。四次接触按位置分为 1、2、1 次。单次接触全部归入后期。

![早期 → 搜索 → 最前 25% · 中期 → 社交 → 邮件 → 中间 50% · 后期 → 付费搜索 → 最后 25%](./assets/attribution-paths.svg)

4. 选择可视化所用模型。位置占比描述路径顺序，实际功劳由模型分配，可能为小数。

5. 在表格查看接触点序列、购买收入、发生关键事件所需天数和接触点数量。比较长路径时保持所选结果一致。
