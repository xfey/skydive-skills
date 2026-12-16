---
name: ga4-channel-groups
title: "自定义渠道组与 UTM 规则顺序"
description: "按首个命中规则归类带标记的广告系列，对比历史渠道归属。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["事件与字段", "渠道组", "创建新的渠道组", "utm_source", "utm_medium"]
sources:
  - title: "自定义渠道组"
    url: "https://support.google.com/analytics/answer/13051316?hl=zh-Hans"
  - title: "默认渠道组"
    url: "https://support.google.com/analytics/answer/9756891?hl=zh-Hans"
---

# 自定义渠道组与 UTM 规则顺序

**管理 → 数据显示 → 渠道组 → 创建新的渠道组**

1. **默认渠道组**采用 Google 定义的规则。复制默认组或其他已有组并命名，保留默认组作基准。

2. 选择**添加新渠道 → 添加条件组**。对于 `utm_source=news&utm_medium=email`，设置**来源**等于 `news` 且**媒介**等于 `email`。

3. **保存渠道 → 重新排序**。具体规则拖到宽泛规则之前，首个命中的渠道获选。点**应用 → 保存组**。

![输入 → utm_medium=email → source=news · 规则一 → news 且 email → 简报 · 规则二 → 全部 email → 剩余流量](./assets/channel-groups.svg)

4. 在**报告 → 流量获取 → 流量获取情况**选择该组的会话级维度。添加带来会话的来源/媒介检查未匹配的流量。

5. 自定义组规则可用于重新归类历史数据。用铅笔修改**主要渠道组**时，主要渠道维度从更改后才按新定义填充。
