---
name: ga4-internal-traffic
title: "内部 IP 规则与永久性数据过滤"
description: "先验证办公网络标记，再从媒体资源排除传入事件。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["数据收集", "配置代码设置", "指定内部流量", "traffic_type"]
sources:
  - title: "过滤掉内部流量"
    url: "https://support.google.com/analytics/answer/10104470?hl=zh-Hans"
---

# 内部 IP 规则与永久性数据过滤

**管理 → 数据收集和修改 → 数据流 → 网站 → 选择数据流 → 配置代码设置 → 展开 → 指定内部流量 → 创建**

1. 为网站规则命名。保留 `traffic_type=internal` 或填写特定地点值。规则负责打标，**启用排除过滤器后，匹配的数据会永久丢失**。

2. 选 IP 匹配类型，输入公网出口 IP 或 CIDR 网段。**添加条件**以“或”连接多个网络。创建规则。

3. 前往**管理 → 数据收集和修改 → 数据过滤器**。修改已有内部过滤器，或点**创建过滤器 → 内部流量**。选**排除**，准确填写相同的参数值。

![IP 匹配 → traffic_type → internal · 测试 → 过滤器名称 → 事件保留 · 已启用 → 排除 → 永久丢失](./assets/internal-traffic.svg)

4. 以**测试**状态保存。等待 24 至 36 小时后打开**探索 → 自由形式**，行放**测试数据过滤器名称**和**事件名称**，值放**事件数**。

5. 对比办公网络和外网访问，再切换为**已启用**。**未启用**只能停止后续过滤，报告和 BigQuery 均无法恢复已排除的事件。
