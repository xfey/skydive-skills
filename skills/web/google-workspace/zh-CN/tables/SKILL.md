---
name: gws-tables
title: "结构化表格、列类型与表格引用"
description: "将已有区域转换为带列类型的表格，用列名引用动态范围。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 表格", "表格", "列类型"]
sources:
  - title: "在 Google 表格中使用表格"
    url: "https://support.google.com/docs/answer/14239833?hl=zh-Hans"
---

# 结构化表格、列类型与表格引用

**Google 表格 → 选中范围 → 格式 → 转换为表格**

- 选区包含一行标题。点击区域上方的表格名称，改为 `Orders` 等名称。各列使用不同的标题。

- 打开列标题菜单，点“编辑列类型”。按字段选择数字格式、日期、下拉菜单、复选框或智能条状标签。

- 类型不符时会出现警告。混合数据可选“无”，不需要输入提示时取消“显示占位符”。

![Orders[Amount] → 8 + 5 = 13 · 新增一行 → Amount = 7 · 求和 → 13 + 7 = 20](./assets/diagram.svg)

- 在表格外输入 `=SUM(Orders[Amount])` 对 Amount 列求和。增删表格行时，引用范围随之更新。

- 粘贴到相邻区域的数据若仍在边框外，从表格菜单调整范围。核对最后一条被纳入汇总的记录。

- “还原为无格式的数据”会保留值并移除表格结构。“删除表格”也会移除数据。
