---
name: numbers-market-functions
title: "股票报价与历史汇率"
description: "选取报价属性，查询指定日期的收盘数据，并按正确方向应用汇率。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["股票报价", "STOCK", "STOCKH", "CURRENCY", "CURRENCYH"]
sources:
  - title: "在 Mac 上的 Numbers 表格中添加股票信息 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan2e9e6d2d4/mac"
  - title: "STOCK 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffa729d49e1c/web"
  - title: "STOCKH 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffaedc3b1296/web"
  - title: "CURRENCY 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffa5d87a8c31/web"
  - title: "CURRENCYH 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffa3e86ad3f3/web"
---

# 股票报价与历史汇率

选取报价属性，查询指定日期的收盘数据，并按正确方向应用汇率。

1. 选择单元格，从工具栏选取**插入 > 股票报价**。按公司或代码搜索，选取**属性**，点按对话框外部插入。

2. 点按**作为公式编辑**查看参数。`=STOCK("AAPL",0)` 通过互联网获取前一交易日的收盘价，无法跟踪盘中逐笔价格。

3. 用 `=STOCKH(A2,0,B2)` 查询 A2 中的代码和 B2 中过去的交易日。属性 0、1、2、3、4 分别表示收盘价、开盘价、最高价、最低价和成交量。

![股票代码 → STOCK → 上次收盘 · 日期 → STOCKH → 0 · 1 · 2 · 3 · 货币 → USD → CNY → 金额 × 汇率](./assets/diagram.svg)

4. 用 `=CURRENCY("USD","CNY")` 取得前一交易日收盘时每单位第一种货币可兑换的第二种货币数量。美元金额乘该汇率得到人民币。交换代码即可反向查询。

5. 用 `=CURRENCYH("USD","CNY",0,B2)` 取得指定日期的收盘汇率。B2 应为日期，结果应显示足够的小数位，以区分细小汇率变化。
