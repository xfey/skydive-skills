---
name: github-web-project-fields
title: "单选、日期与数字字段"
description: "配置选项、安排日期，并用数字字段计算合计值。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["项目管理", "Projects v2", "Single select", "Number", "Date"]
sources:
  - title: "GitHub Docs · 关于文本和数字字段"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/understanding-fields/about-text-and-number-fields"
  - title: "GitHub Docs · 关于日期字段"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/understanding-fields/about-date-fields"
  - title: "GitHub Docs · 关于单选字段"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/understanding-fields/about-single-select-fields"
---

# 单选、日期与数字字段

1. 在项目表格最右侧表头点 **+ → New field**，命名并选择字段类型。

2. **Single select** 每项只能选一个值。在 **Options** 输入选项后点 **Save**，该字段可用作看板列。

3. 在 **… → Settings** 选字段，点铅笔编辑选项的颜色和说明，也可为字段指定默认选项。

![Single select → 优先级 · P1 · Date → 到期日 · 2026-12-18 · Number → 估算值 · 5](./assets/project-fields.svg)

4. 具体日期选 **Date**，点单元格用日历选取。两个日期字段可作为路线图条形的两端。

5. 估算用 **Number**。单元格填 `5`，单位写在字段名中，便于按数字排序和图表求和。

6. 隐藏列仍保留字段值。另一表格可从表头 **+** 显示已有字段，无需重复创建。
