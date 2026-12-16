---
name: gws-pivot-tables
title: "数据透视表布局与下钻明细"
description: "摆放维度与数值、显示百分比并查看汇总背后的源记录。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 表格", "数据透视表", "下钻"]
sources:
  - title: "创建和使用数据透视表"
    url: "https://support.google.com/docs/answer/1272900?hl=zh-Hans"
  - title: "自定义数据透视表"
    url: "https://support.google.com/docs/answer/7572895?hl=zh-Hans"
---

# 数据透视表布局与下钻明细

**Google 表格 → 选中含标题的源区域 → 插入 → 数据透视表**

- 源区域每列都要有标题。确认范围，选择新工作表或现有工作表中的空白位置。

- 编辑器中点“行 → 添加”选择类别，点“列 → 添加”选择时间段。在第一个行字段下再添加一项可形成层级。

- 在“值 → 添加”中选数值字段。“汇总依据”选 SUM 求总和，选 COUNTA 统计非空项。

![类别 / Q1 / Q2 / 总计 · A / 3 / 7 / 10 · B / 4 / 6 / 10 · 总计 / 7 / 13 / 20](./assets/diagram.svg)

- 在显示方式中选择行、列或总计百分比。选择决定分母。将字段添加两次可同时保留原合计。

- 用“过滤器 → 添加”限定源记录。新增数据后，核对源范围与手动勾选的筛选值是否覆盖新记录。

- 双击数值单元格，在新工作表查看组成该数字的源记录。需要重算透视表时应修改原始数据。
