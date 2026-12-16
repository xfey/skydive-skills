---
name: libreoffice-calc-regression
title: "回归分析输入与诊断"
description: "设置解释变量、响应值与残差输出。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "回归分析", "残差", "统计"]
sources:
  - title: "回归分析"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/statistics_regression.html"
  - title: "趋势线"
    url: "https://help.libreoffice.org/latest/zh-CN/text/schart/01/04050100.html"
---

# 回归分析输入与诊断

打开`数据 > 统计 > 回归分析`，为分析结果表预留空白区域。

1. 指定解释变量的 X 区域和一组 Y 响应值。保持观测对应，包含标题时注明。

2. 按列或行分组，选择线性、对数或幂回归。需要取对数的变量应为正数。

![输入 · 模型 · 诊断](./assets/calc-regression.svg)

3. 按需设置置信水平并输出残差。强制截距为零会限制拟合关系。

4. 结合标准误差和 R² 解读系数。残差中的规律可能揭示单一拟合指标无法显示的弯曲趋势。
