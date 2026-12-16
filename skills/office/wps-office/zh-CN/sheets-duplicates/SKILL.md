---
name: wps-office-sheets-duplicates
title: "重复项高亮、拒绝录入与删除"
description: "先标记重复值，再指定用于判断整行重复的关键列。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "高亮", "编号", "编号与日期"]
sources:
  - title: "WPS表格重复项功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2104459964575240194"
  - title: "WPS Sheets Duplicates Feature User Guide"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2104459964575240194-wps-sheets-duplicates-feature-user-guide"
---

# 重复项高亮、拒绝录入与删除

表格中选中关键列，点 `数据 > 重复项 > 设置高亮重复项`。重复值会带上底色。

1. **统计重复次数** 可查看出现频次。**清除高亮重复项** 仅取消标色，保留数据行。

2. **拒绝录入重复项** 限制后续输入。已有重复仍需另行处理，取消限制用 **清除拒绝录入限制**。

![高亮 · 编号 · 编号与日期](./assets/sheets-duplicates.svg)

3. 删除前选完整数据区，点 `数据 > 删除重复项`。排除表头，只勾选判断重复所依据的列。

4. 仅选编号时，同编号只留一条；同时选编号和日期时，不同日期可共存。先排序把要保留的行放在前面。
