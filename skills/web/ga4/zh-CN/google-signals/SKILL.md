---
name: ga4-google-signals
title: "Google 信号与分区域收集"
description: "按区域控制 Google 信号收集，排查受众特征数据缺失。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["诊断与管理", "数据收集", "Google 信号数据收集"]
sources:
  - title: "为 Google Analytics 媒体资源启用 Google 信号"
    url: "https://support.google.com/analytics/answer/9445345?hl=zh-Hans"
  - title: "最低数据量简介"
    url: "https://support.google.com/analytics/answer/9383630?hl=zh-Hans"
---

# Google 信号与分区域收集

**管理 → 数据收集和修改 → 数据收集 → Google 信号数据收集**

1. 编辑者可开启**启用 Google 信号数据收集**。所用数据来自已登录 Google 且启用广告个性化的符合条件用户。

2. 检查区域控件。首次启用时覆盖所有区域。打开区域选择器，关闭不应收集的区域并点**应用**。

3. 收集和广告个性化分开管理。将受众群体用于关联产品前，核对媒体资源的广告个性化设置。

![Google 用户 → 已登录 → 广告个性化 · 区域 → 启用收集 → 符合条件的数据 · 报告 → 受众特征 → 适用最低数据量](./assets/google-signals.svg)

4. 在**报告 → 用户属性 → 受众特征详情**选择年龄或性别。若缺行，点质量指示器。即使启用信号，人数很少的群组也可能被隐藏。

5. 可延长查看期间或扩大分组。Google 信号独立于**在报告中使用的 ID**中的 User-ID、设备 ID 和建模选项。
