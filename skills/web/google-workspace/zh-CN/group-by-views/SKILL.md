---
name: gws-group-by-views
title: "分组依据视图与列汇总"
description: "原地按字段分组，调整各列汇总方式并保存视图。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 表格", "分组依据视图", "汇总"]
sources:
  - title: "在 Google 表格中使用表格"
    url: "https://support.google.com/docs/answer/14239833?hl=zh-Hans"
---

# 分组依据视图与列汇总

**Google 表格 → 表格 → 视图 → 创建分组依据视图**

- 普通范围先用“格式 → 转换为表格”。这里按表格的列标题进行分组。

- 选择类别列，也可打开列标题箭头并选择“分组依据”列。字段值相同的行会显示在一起。

- 点类别行中的下拉箭头更换列汇总方式。金额可选“总和”，比率可选“平均值”。

![分组 / 行数 / 总和 / 平均值 · A / 2 / 12 / 6 · B / 3 / 21 / 7 · C / 1 / 9 / 9](./assets/diagram.svg)

- 比较“计数”“已填充”和“空”，区分组内记录数与填写情况。创建后核对各列自动应用的汇总方式。

- “视图 → 视图选项 → 刷新视图”可根据新数据重新分组。也可在同一菜单隐藏汇总，仅查看明细。

- 新建视图默认为临时视图。编辑者可在重新加载前点“保存视图”，以后从表格菜单按名称打开，其他人的当前视图不变。
