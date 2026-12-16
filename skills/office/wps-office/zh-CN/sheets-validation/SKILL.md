---
name: wps-office-sheets-validation
title: "下拉列表来源与无效数据圈释"
description: "限制输入内容，设置警告级别，定位已有违规数据。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "有效性", "来源", "允许", "无效"]
sources:
  - title: "WPS表格下拉列表功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2104459914361032706"
  - title: "WPS表格数据有效性功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2104459956807389186"
  - title: "WPS Sheets Data Validation Guide for Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2120358286883373058-wps-sheets-data-validation-guide-for-mac"
---

# 下拉列表来源与无效数据圈释

表格中选中输入区域，点 `数据 > 下拉列表`，用 **+** 手动添加选项，或从单元格选择下拉选项。

1. 要引用列表，打开 `数据 > 有效性`，允许类型选 **序列**，来源填 `=$H$2:$H$8`。绝对引用可防止复制时范围偏移。

2. 勾选 **提供下拉箭头** 并设置输入提示。停止型警告可拦截非法输入，警告或信息型允许确认后继续。

![来源 · 允许 · 无效](./assets/sheets-validation.svg)

3. 用 `数据 > 有效性 > 圈释无效数据` 标出已有或粘贴进来且违反规则的内容。

4. **清除验证标识圈** 只去标记。在有效性对话框点 **全部清除** 会删除选区规则，保留原值。
