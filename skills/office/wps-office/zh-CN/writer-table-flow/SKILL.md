---
name: wps-office-writer-table-flow
title: "跨页表格与重复标题"
description: "控制表格宽度、跨页标题和单行跨页行为。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 文字", "标题行", "续页", "拆表"]
sources:
  - title: "WPS文字表格工具功能使用指南"
    url: "https://help.wps.cn/c/docs-bjyxz/2104742033792552962"
  - title: "如何设置word的表格标题行重复？"
    url: "https://help.wps.cn/c/docs-cjwt/2114920581983363074"
---

# 跨页表格与重复标题

点击文字中的表格，展开 `表格工具 > 自动调整`。**根据窗口调整表格** 使表宽适应版心。

1. **根据内容调整表格** 会随长内容改变列宽。需要稳定对齐时单独固定列宽。

2. 从首行开始连续选中标题行，点 `表格工具 > 重复标题`。自动分页时续页会带上标题。

![标题行 · 续页 · 拆表](./assets/writer-table-flow.svg)

3. 打开 `表格属性 > 行`。短记录取消 **允许表格跨页断行**，单行可能高于一页时应允许断行。

4. 手动拆表会产生新的首行。修改重复标题时回到原表第一行操作。
