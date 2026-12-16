---
name: ga4-sequence-audience
title: "序列细分与生成受众群体"
description: "按时限规定步骤顺序，将用户规则用于持续更新的受众群体。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["细分与受众", "细分用户群", "添加序列"]
sources:
  - title: "细分生成工具"
    url: "https://support.google.com/analytics/answer/9304353?hl=zh-Hans"
  - title: "应用细分和过滤器并查看用户"
    url: "https://support.google.com/analytics/answer/9328518?hl=zh-Hans"
  - title: "创建、修改和归档受众群体"
    url: "https://support.google.com/analytics/answer/9267572?hl=zh-Hans"
---

# 序列细分与生成受众群体

**探索 → 变量 → 细分 → + → 创建新细分 → 细分用户群 → 添加序列**

1. 选**在所有会话内**或**在同一会话内**。序列条件适用于用户细分，普通“且”条件不限定先后。

2. 设首个事件，点**添加步骤**。**直接后跟**要求相邻，**间接后跟**允许中间出现 `scroll` 等事件。

3. 用时钟限定步骤间隔，或用序列时间限制约束全程。应用细分并核对评估所用的日期范围。

![步骤一 → view_item → 开始计时 · 中间事件 → scroll → 允许间接后跟 · 步骤二 → add_to_cart → 10 分钟以内](./assets/sequence-audience.svg)

4. 在细分面板选**建立受众群体**。也可右键表格单元格，选**基于所选数据创建细分**进入此面板。检查带入的规则，命名并设定成员资格有效期，以营销者或更高权限保存。

5. **保存到媒体资源**可共享细分定义。受众群体成员会随时间更新、到期，当前人数可能与历史细分不同。
