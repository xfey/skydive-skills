---
name: ga4-predictive-audiences
title: "预测性受众群体与模型资格"
description: "选择可用的预测模板，排查购买或流失预测不可用的原因。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["细分与受众", "建议的受众群体", "预测"]
sources:
  - title: "预测性受众群体"
    url: "https://support.google.com/analytics/answer/9805833?hl=zh-Hans"
  - title: "预测性指标"
    url: "https://support.google.com/analytics/answer/9846734?hl=zh-Hans"
---

# 预测性受众群体与模型资格

**管理 → 数据显示 → 受众群体 → 新建受众群体 → 建议的受众群体 → 预测**

1. 选标有**可以使用**的模板。模板不可选时，检查对应模型是否已满足资格条件。

2. 购买概率预测过去 28 天活跃用户未来 7 天的购买行为。流失概率估计过去 7 天活跃用户未来 7 天不再活跃的可能性。

3. 购买预测需检查 `purchase` 或 `in_app_purchase` 事件及 `value`、`currency`。预测收入展望未来 28 天。

![购买 → 近 28 天活跃 → 未来 7 天 · 流失 → 近 7 天活跃 → 未来 7 天 · 收入 → 近 28 天活跃 → 未来 28 天](./assets/predictive-audiences.svg)

4. 过去 28 天中的一个七天时段内，满足相关条件与未满足条件的回访用户都需至少 1,000 人。模型质量还需持续达标。

5. 检查预测范围、排除项和成员资格有效期后**保存**。符合资格时预测每天更新，无预测结果的用户可能无法入群。
