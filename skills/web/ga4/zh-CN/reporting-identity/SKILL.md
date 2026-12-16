---
name: ga4-reporting-identity
title: "混合、实测与基于设备的报告 ID"
description: "比较身份识别方式，确认是否仍受最低数据量限制。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["诊断与管理", "在报告中使用的 ID", "User-ID"]
sources:
  - title: "在报告中使用的 ID"
    url: "https://support.google.com/analytics/answer/10976610?hl=zh-Hans"
  - title: "最低数据量简介"
    url: "https://support.google.com/analytics/answer/9383630?hl=zh-Hans"
---

# 混合、实测与基于设备的报告 ID

**管理 → 数据显示 → 在报告中使用的 ID**

1. 比较前记下当前选项。**保存**会更改整个媒体资源的报告方式。采集与处理保持不变，可切回原选项。

2. **混合**依次使用 User-ID、设备 ID 和符合条件的建模数据。建模需要足够的实测数据且符合意见征求模式的要求。

3. **实测**优先使用 User-ID，缺失时使用设备 ID。与混合对照，可观察建模对活跃用户数的影响。

![混合 → User-ID → 设备 ID → 再用建模 · 实测 → User-ID → 设备 → 不用建模 · 基于设备 → 只用设备 ID → 忽略 User-ID](./assets/reporting-identity.svg)

4. 必要时点**全部显示**。**基于设备**只使用网站客户端 ID 或应用实例 ID。同一登录用户使用两台设备可能计两人。

5. 重开相同日期范围，查看数据质量提示。基于设备可改变计数，无法保证显示受最低数据量限制的行。可扩大时间范围或移除受众特征明细。
