---
name: power-bi-calculation-groups
title: "计算组与动态格式字符串"
description: "对多个显式度量值复用时间计算，并单独指定各计算项的格式。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["计算组", "计算项", "SELECTEDMEASURE", "动态格式字符串"]
sources:
  - title: "创建计算组 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/calculation-groups"
  - title: "使用模型资源管理器 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/model-explorer"
  - title: "为度量值创建动态格式字符串 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/desktop-dynamic-format-strings"
---

# 计算组与动态格式字符串

计算项在当前筛选上下文中改写选中的度量值。

1. 在**模型视图**点功能区**计算组**。出现提示时启用**阻止隐式度量值**，值区域使用显式度量值。

2. 在**模型资源管理器**命名首个计算项，输入 `SELECTEDMEASURE()` 保留原值。右键单击组 → **新建计算项**。

![同一度量值的三个计算项](./assets/controls.svg)

3. 有相关日期表时，用 `CALCULATE(SELECTEDMEASURE(), SAMEPERIODLASTYEAR('Date'[Date]))` 计算上年同期。

4. 增长率项用 `VAR PY = CALCULATE(SELECTEDMEASURE(), SAMEPERIODLASTYEAR('Date'[Date])) RETURN DIVIDE(SELECTEDMEASURE()-PY, PY)`。在**属性**打开**动态格式字符串**，输入 `"0.0%"`。

5. 将计算组列放入矩阵的列，将度量值放入值区域。多个组共用时在模型资源管理器设置优先级，高者先应用。
