---
name: tableau-forecast
title: "指数平滑与预测区间"
description: "指定时间粒度、排除未完结周期，比较平滑模型和预测的不确定性。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["预测", "季节性", "预测区间"]
sources:
  - title: "Tableau · 创建预测"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/forecast_create.htm"
  - title: "Tableau · 配置预测选项"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/forecast_options.htm"
  - title: "Tableau · Tableau 中的预测工作原理"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/forecast_how_it_works.htm"
  - title: "Tableau · 查看预测说明"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/forecast_describe.htm"
---

# 指数平滑与预测区间

指数平滑对近期观测赋予较高权重，可加入趋势和周期性季节成分。

1. 用连续日期和度量生成时间序列。选**分析 → 预测 → 显示预测**。若无法使用，先移除表计算与合计。

2. 打开**预测选项**。将**预测长度**设为精确周期数或截止日期。在**源数据**调整聚合方式，用**忽略最后**去掉未结束的周期。

![源数据 · 季节性 · 预测](./assets/controls.svg)

3. 先用**自动**。在**自定义**中，波动幅度基本固定时选**累加**季节性，随正值水平成比例变化时选**累乘**。

4. 显示预测区间以呈现未来标记的不确定性。用**分析 → 预测 → 描述预测**查看选定模型、季节长度与 MAE 等误差。
