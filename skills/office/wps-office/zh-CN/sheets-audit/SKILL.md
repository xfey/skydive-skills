---
name: wps-office-sheets-audit
title: "追踪引用关系与逐步求值"
description: "双向追踪公式依赖，逐层查看嵌套表达式。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "引用单元格", "从属单元格", "求值"]
sources:
  - title: "WPS表格追踪引用单元格功能使用指南"
    url: "https://help.wps.cn/c/et-gsyhs/2104459972582166529"
  - title: "WPS表格追踪从属单元格功能使用指南"
    url: "https://help.wps.cn/c/et-gsyhs/2104459972305342465"
  - title: "WPS表格公式求值功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2104459971017691137"
---

# 追踪引用关系与逐步求值

选中公式格，点 `公式 > 追踪引用单元格`，箭头从输入格指向选中的结果格。

1. 选输入格点 **追踪从属单元格**，找出改动后会受影响的公式。支持多层追踪时再次点击可展开下一层。

2. 用 **移去箭头** 分方向或一次移除全部追踪线，不会删除公式。

![引用单元格 · 从属单元格 · 求值](./assets/sheets-audit.svg)

3. 选 `公式 > 公式求值`。下划线标出待计算部分，逐次点 **求值** 可用结果替代当前表达式。

4. 下划线引用另一公式时点 **步入**，用 **步出** 返回外层，可追溯最先产生错误的位置。
