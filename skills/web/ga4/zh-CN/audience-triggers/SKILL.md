---
name: ga4-audience-triggers
title: "加入与刷新受众群体时触发事件"
description: "用户满足条件时生成事件，并控制已有成员是否再次触发。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["细分与受众", "受众群体触发器", "+ 新建"]
sources:
  - title: "受众群体触发器"
    url: "https://support.google.com/analytics/answer/9934109?hl=zh-Hans"
  - title: "创建、修改和归档受众群体"
    url: "https://support.google.com/analytics/answer/9267572?hl=zh-Hans"
---

# 加入与刷新受众群体时触发事件

**管理 → 数据显示 → 受众群体 → 新建受众群体 → 创建自定义受众群体 → 受众群体触发器 → + 新建**

1. 先定义受众群体条件。触发器位于条件构建器右侧，在系统评估成员资格时运行。

2. 输入独立事件名称如 `qualified_buyer`。避免复用原始 `purchase` 名称，否则会混合不同信号。

3. 只在加入时触发就保持附加选项关闭。选中 **在受众群体成员资格刷新时额外创建一个事件（每天最多一次）** 后，现有成员再次符合条件也可触发。

![资格 → 符合条件 → 用户加入 · 加入 → 新成员 → 触发事件 · 刷新选项 → 已有成员 → 每天最多一次](./assets/audience-triggers.svg)

4. 点**保存**确认触发器，再保存受众群体。处理完成后在**报告 → 互动度 → 事件**查找新事件。

5. 每个媒体资源最多 20 个受众群体触发器事件。此类事件不能再作为受众群体条件。需要时单独标记为关键事件。
