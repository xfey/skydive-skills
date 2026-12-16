---
name: power-bi-iterators-variables
title: "SUMX、AVERAGEX、RANKX 与 VAR 调试"
description: "选择迭代粒度和并列排名规则，检查 DAX 中间结果。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["DAX", "SUMX", "AVERAGEX", "RANKX", "VAR"]
sources:
  - title: "RANKX | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/dax/rankx-function-dax"
  - title: "使用变量来改进你的 DAX 公式 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/dax/best-practices/dax-variables"
  - title: "了解 Power BI Desktop 中的 DAX 基础知识 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-quickstart-learn-dax-basics"
  - title: "Power BI Desktop 中的键盘快捷方式 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/desktop-accessibility-keyboard-shortcuts"
---

# SUMX、AVERAGEX、RANKX 与 VAR 调试

迭代函数逐行计算第一个参数所提供的表，输入表决定比较单位。

1. 用**建模 → 新建度量值**输入 `Total = SUMX(Fact, Fact[Qty] * Fact[Rate])`，先逐行相乘再求和。

2. `AVERAGEX(VALUES(Dim[Key]), [Total])` 给每个非空计算结果相同权重。按事实行平均则出现次数多的键权重更高。

![并列后的降序排名](./assets/controls.svg)

3. 在键所在行用 `RANKX(ALLSELECTED(Dim[Key]), [Total], , DESC, DENSE)`。两行并列第一后，第三行用 `DENSE` 得 2，用 `SKIP` 得 3。

4. 写 `VAR Pool = ALLSELECTED(Dim[Key]) RETURN COUNTROWS(Pool)` 查看比较集大小。再把返回表达式换成基于 `Pool` 的排名。

5. `Ctrl+J` 展开 DAX 公式栏。把 `[Total]` 放在迭代函数内部，外部已求值的标量变量对所有候选行都相同。
