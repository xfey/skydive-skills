---
name: ga4-data-quality
title: "抽样、最低数据量与数据质量"
description: "查看质量提示，根据限制类型选择扩大或缩小日期范围。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["报告工具", "打开探索", "右上角数据质量指示器", "抽样", "最低数据量"]
sources:
  - title: "“探索”工具使用入门"
    url: "https://support.google.com/analytics/answer/7579450?hl=zh-Hans"
  - title: "最低数据量简介"
    url: "https://support.google.com/analytics/answer/9383630?hl=zh-Hans"
  - title: "数据抽样简介"
    url: "https://support.google.com/analytics/answer/13331292?hl=zh-Hans"
---

# 抽样、最低数据量与数据质量

**探索 → 打开探索 → 右上角数据质量指示器**

1. 悬停或点击绿色对勾或彩色盾牌。绿色表示使用了全部可用数据。黄色、橙色或红色警示随界面而异。先读提示与百分比，再判断数据缺失原因。

2. **抽样**用部分事件估算结果。标准媒体资源的事件级查询上限为 1,000 万事件。查看所用数据占比。缩短日期范围减少查询的事件，再打开指示器。

3. **最低数据量**限制会隐藏人数很少的群组以保护隐私。扩大日期范围或移除过细的受众特征维度。被隐藏的值不能当作零。

![抽样 → 事件太多 → 缩短日期范围 · 最低数据量 → 用户太少 → 扩大日期范围 · 其他 → 唯一值太多 → 换用较粗维度](./assets/data-quality.svg)

4. 报告的“其他”行归并超出上限的不同值。改用较粗粒度的维度。若提示请求不兼容，应更换冲突字段，调整日期无效。

5. 若只有早期日期为空，检查**管理 → 数据收集和修改 → 数据保留**。延长期限无法恢复已删除的事件历史。
