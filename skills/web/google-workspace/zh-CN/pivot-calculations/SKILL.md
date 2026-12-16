---
name: gws-pivot-calculations
title: "数据透视表计算字段与汇总比率"
description: "在透视表内引用汇总后的源字段，计算加权比率。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 表格", "计算字段", "数据透视表"]
sources:
  - title: "创建和使用数据透视表"
    url: "https://support.google.com/docs/answer/1272900?hl=zh-Hans"
---

# 数据透视表计算字段与汇总比率

**Google 表格 → 数据透视表 → 修改 → 值 → 添加 → 计算字段**

- 源数据包含数值字段 `Amount` 和 `Units`，在“行”中添加分组。公式中的字段名须与源标题一致。

- 命名字段并输入 `=SUM(Amount)/SUM(Units)`。在“列”标签页插入字段，在“函数”标签页选择可用函数。

- 聚合表达式的“汇总依据”选“自定义”，点“添加”。公式在透视表各组内分别计算。

![记录 / 金额 / 数量 / 比率 · 1 / 20 / 2 / 10 · 2 / 60 / 3 / 20 · 合计 / 80 / 5 / 16](./assets/diagram.svg)

- 若两条记录的（金额，数量）为 (20, 2) 和 (60, 3)，合并后比率为 80 ÷ 5 = 16。直接平均两行的比率则为 15。

- 用 `=IF(SUM(Units)=0,"",SUM(Amount)/SUM(Units))` 让数量合计为零的组显示为空。

- 含空格的字段名用引号括起，如 `=SUM('Net Amount')`。若结果异常，把两个源字段的总和放到计算字段旁核对。
